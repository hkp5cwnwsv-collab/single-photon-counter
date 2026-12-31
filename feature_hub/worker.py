"""The thread each feature works in, so a slow feature can't hold up the window or the counting."""

import queue
import threading
import time
import traceback

STOP = object() #puts it into the queue to say no more jobs please

class FeatureWorker:
    #report_done(worked,result) and report_failed(worker, message) are called from this thread
    def __init__(self, name, report_done, report_failed):
        self.report_done = report_done
        self.report_failed = report_failed
        self.jobs = queue.Queue() #a line of waiting jobs, safe to use from two threads
        self.cancelled = False
        self.job_started = None #what the current job began, none between jobs
        self.thread = threading.Thread(target=self.work, name=f"feature {name}", daemon=True) #daemon cant keep the app open
        self.thread.start()

    def add(self, method, data):
        self.jobs.put((method, data))

    #does the job already in line, then ends
    def finish(self):
        self.jobs.put(STOP)

    #skips the jobs in line, cant stop a that is currently being run
    def cancel(self):
        self.cancelled = True
        self.jobs.put(STOP) #wakes up thread if it was waiting

    #seconds the current job has taken 
    def busy_for(self):
        started = self.job_started
        return 0 if started is None else time.monotonic() - started

    #everything below runs in the feature's own thread
    def work(self):
        while True:
            job = self.jobs.get() #waits until there is job
            if job is STOP or self.cancelled:
                return
            method, data =job
            self.job_started = time.monotonic()
            try:
                result = method(data)
            except Exception as e:
                traceback.print_exc() #full error printed in terminal
                self.report(self.report_failed, f"{type(e).__name__}: {e}")
                return
            finally:
                self.job_started = None
            if result is not None:
                self.report(self.report_done, result)

    def report(self, send, value):
        try:
            send(self, value)
        except RuntimeError: #app closed 
            pass