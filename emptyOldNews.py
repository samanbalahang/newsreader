import os
import shutil

def empty_news_folder(folder_name='my_real_news'):
    """Deletes all files inside the specified folder."""
    if os.path.exists(folder_name):
        print(f"🧹 Cleaning up the '{folder_name}' folder...")
        
        # Loop through all files and subdirectories
        for filename in os.listdir(folder_name):
            file_path = os.path.join(folder_name, filename)
            try:
                # Check if it's a file or a link, then delete
                if os.path.isfile(file_path) or os.path.islink(file_path):
                    os.unlink(file_path)
                # If it's a directory, delete the whole directory
                elif os.path.isdir(file_path):
                    shutil.rmtree(file_path)
            except Exception as e:
                print(f'❌ Failed to delete {file_path}. Reason: {e}')
        
        print("✅ Folder is now empty.")
    else:
        print(f"⚠️ Folder '{folder_name}' does not exist. Nothing to clean.")

if __name__ == "__main__":
    empty_news_folder()