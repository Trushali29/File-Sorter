import time
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

class MyHandler(FileSystemEventHandler):

    def on_modified(self, event):
        if not event.is_directory:
            print(f'\n\nFile {event.src_path} has been modified')
        
        else:
            print(f'\n\n Directory {event.src_path} has been modified')
    
    def on_created(self, event):
        if event.is_directory:
            print(f'\n\n Folder Created: {event.src_path} has been created')

    def on_deleted(self, event):
        print(f'\n\n File {event.src_path} has been deleted')

    def on_moved(self, event):
        if not event.is_directory:
            print(f'\n\n File moved from {event.src_path} \n to {event.dest_path}')


if __name__ == '__main__':
    # add your folder path in which this file sorting will work 
    path = r'C:/Users/trush/Downloads'
    event_handler = MyHandler()
    observer = Observer()
    observer.schedule(event_handler, path, recursive=True )
    observer.start()
    
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
        observer.join()