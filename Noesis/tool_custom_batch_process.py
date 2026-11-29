from inc_noesis import *
import os
import subprocess
import time
import threading
import shutil
import ctypes

try:
    import queue
except ImportError:
    import Queue as queue

# Bind native Windows OS API functions for window tracking
User32 = ctypes.windll.user32
WM_CLOSE = 0x0010

# Thread-safe tracker to bridge the window monitor loop with the model exporter loop
class CrashTracker:
    def __init__(self):
        self.window_error_detected = False

def registerNoesisTypes():
    handle = noesis.registerTool("Interactive Custom Batch", launchBatchWorkflow, 
"Leak-free fast batch process with real-time text file logging.")
    return 1

def enqueue_output(out_stream, stream_queue, stop_event):
    try:
        for line in iter(out_stream.readline, ''):
            if stop_event.is_set():
                break
            stream_queue.put(line)
    except:
        pass
    finally:
        try: out_stream.close()
        except: pass

def error_window_watcher(stop_event, tracker):
    """Continuously scans desktop UI targets for the Noesis Python Error popup panel."""
    while not stop_event.is_set():
        hwnd = User32.FindWindowW(None, "Noesis Python Error")
        if hwnd != 0:
            tracker.window_error_detected = True
            User32.PostMessageW(hwnd, WM_CLOSE, 0, 0)
        time.sleep(0.02)
def launchBatchWorkflow(toolIndex):
    # 1. PERMANENT SYSTEM DEFAULTS
    default_in_ext = ".model"
    default_out_ext = ".obj"
    default_rule = "$inpath$\\$inname$.$outext$"
    default_params = ""
    default_folder = "d:\\Download\\D2R_dump\\"

    print("=========================================")
    print("Initializing Crash-Proof Quarantine Batch...")
    print("=========================================")

    # 2. SEQUENTIAL INPUT DIALOGS
    in_ext = noesis.userPrompt(noesis.NOEUSERVAL_STRING, "1. Input Extension", "Enter input format extension:", default_in_ext)
    if in_ext is None: return 0
    out_ext = noesis.userPrompt(noesis.NOEUSERVAL_STRING, "2. Output Extension", "Enter output conversion extension:", default_out_ext)
    if out_ext is None: return 0
    path_rule = noesis.userPrompt(noesis.NOEUSERVAL_STRING, "3. Path Rule Layout", "Define destination layout variables:", default_rule)
    if path_rule is None: return 0
    params = noesis.userPrompt(noesis.NOEUSERVAL_STRING, "4. Advanced Parameters", "Enter exporter flags (or leave empty):", default_params)
    if params is None: return 0
    target_folder = noesis.userPrompt(noesis.NOEUSERVAL_FOLDERPATH, "5. Target Source Folder", "Choose the directory containing models to process:", default_folder)
    if not target_folder or not os.path.exists(target_folder):
        print("Batch Cancelled: Invalid folder path.")
        return 0

    if not in_ext.startswith("."): in_ext = "." + in_ext
    if not out_ext.startswith("."): out_ext = "." + out_ext
    out_ext_clean = out_ext.lstrip(".")

    target_folder = os.path.normpath(target_folder)
    quarantine_base = os.path.normpath(os.path.join(target_folder, "_CrashedModels"))
    log_file_path = os.path.normpath(os.path.join(target_folder, "batch_failed_files_log.txt"))

    if os.path.exists(log_file_path):
        try: os.remove(log_file_path)
        except: pass

    script_dir = os.path.dirname(os.path.abspath(__file__))
    plugins_dir = os.path.dirname(script_dir)
    noesis_root_dir = os.path.dirname(plugins_dir)
    noesis_exe_path = os.path.join(noesis_root_dir, "Noesis.exe")

    print("Processing assets quietly in background...")
    converted_count = 0; failed_count = 0
    start_time = time.time()

    watcher_stop = threading.Event()
    tracker = CrashTracker()
    watcher_thread = threading.Thread(target=error_window_watcher, args=(watcher_stop, tracker))
    watcher_thread.daemon = True
    watcher_thread.start()

    try:
        for root, dirs, files in os.walk(target_folder):
            current_root = os.path.normpath(root)
            if current_root.startswith(quarantine_base):
                continue
            
            for file in files:
                if file.lower().endswith(in_ext.lower()):
                    full_in_path = os.path.normpath(os.path.join(current_root, file))
                    base_name, _ = os.path.splitext(file)
                    
                    full_out_path = path_rule.replace("$inpath$", current_root).replace("$inname$", base_name).replace("$outext$", out_ext_clean)
                    full_out_path = os.path.normpath(full_out_path)

                    if os.path.exists(full_out_path):
                        try: os.remove(full_out_path)
                        except: pass

                    tracker.window_error_detected = False
                    detected_error = "Plugin crashed during structural model data load context."

                    cmd = [noesis_exe_path, "?cmode", full_in_path, full_out_path, "-noewin", "-bnoepyerr"]
                    if params.strip():
                        cmd.extend(params.strip().split())

                    process = None; t_out = None; t_err = None
                    stop_threads_event = threading.Event()
                    report_entry = ""

                    try:
                        process = subprocess.Popen(
                            cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                            creationflags=0x08000000, universal_newlines=True
                        )
                        
                        q = queue.Queue()
                        t_out = threading.Thread(target=enqueue_output, args=(process.stdout, q, stop_threads_event))
                        t_err = threading.Thread(target=enqueue_output, args=(process.stderr, q, stop_threads_event))
                        t_out.daemon = True; t_err.daemon = True
                        t_out.start(); t_err.start()
                        
                        while process.poll() is None:
                            if tracker.window_error_detected:
                                break
                            try:
                                while True:
                                    line = q.get_nowait()
                                    if any(k in line.lower() for k in ["error", "failed", "traceback", "line", "exception"]):
                                        detected_error = line.strip()
                            except queue.Empty:
                                pass
                            time.sleep(0.01)

                        try:
                            while True:
                                line = q.get_nowait()
                                if any(k in line.lower() for k in ["error", "failed", "traceback", "line", "exception"]):
                                    detected_error = line.strip()
                        except queue.Empty:
                            pass

                        is_file_missing = not os.path.exists(full_out_path)
                        is_file_empty = False if is_file_missing else (os.path.getsize(full_out_path) == 0)

                        if tracker.window_error_detected or is_file_missing or is_file_empty or process.returncode != 0:
                            failed_count += 1
                            print("!! CRASHED/FAILED: " + file)
                            
                            try: process.kill()
                            except: pass
                            try: process.wait()
                            except: pass

                            # FIX: Build the entry explicitly BEFORE moving the file off disk
                            report_entry = "Model Name: " + file + "\n"
                            report_entry += "Original Path: " + full_in_path + "\n"
                            report_entry += "Error Summary: " + (detected_error if not tracker.window_error_detected else "Intercepted and automatically bypassed 'Noesis Python Error' load window.") + "\n"
                            report_entry += "--------------------------------------------------\n"

                            # Isolate folders and preserve path structures
                            rel_path = os.path.relpath(current_root, target_folder)
                            dest_quarantine_dir = quarantine_base if rel_path == "." else os.path.normpath(os.path.join(quarantine_base, rel_path))
                                
                            if not os.path.exists(dest_quarantine_dir):
                                os.makedirs(dest_quarantine_dir)
                            
                            quarantine_file_path = os.path.join(dest_quarantine_dir, file)
                            try:
                                shutil.move(full_in_path, quarantine_file_path)
                            except Exception as move_err:
                                report_entry += "Quarantine Move Error: " + str(move_err) + "\n"
                        else:
                            converted_count += 1
                            print("SUCCESS: " + file)

                    except Exception as sys_err:
                        failed_count += 1
                        print("!! CRITICAL WRAPPER EXCEPTION: " + file)
                        report_entry = "Model Name: " + file + "\n"
                        report_entry += "Original Path: " + full_in_path + "\n"
                        report_entry += "Error Summary: " + str(sys_err) + "\n"
                        report_entry += "--------------------------------------------------\n"

                    finally:
                        stop_threads_event.set()
                        if process:
                            try: process.stdout.close()
                            except: pass
                            try: process.stderr.close()
                            except: pass
                            try: process.kill()
                            except: pass
                            try: process.wait()
                            except: pass
                        if t_out:
                            try: t_out.join()
                            except: pass
                        if t_err:
                            try: t_err.join()
                            except: pass
                        
                        # Fix: Ensure file streams open under explicit append operations with safety handles
                        if report_entry:
                            try:
                                with open(log_file_path, "a", encoding="utf-8") as append_log:
                                    append_log.write(report_entry)
                                    append_log.flush()
                            except:
                                pass
    finally:
        watcher_stop.set()
        try: watcher_thread.join()
        except: pass

    elapsed_time = time.time() - start_time
    print("\n=========================================")
    print("BATCH PROCESS COMPLETE SUMMARY")
    print("=========================================")
    print("Successful Conversions : " + str(converted_count))
    print("Failed Conversions     : " + str(failed_count))
    return 1