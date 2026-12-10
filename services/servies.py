from models.data_models import To_DO_List
from storage.json_file import load_file, save_file


def create_new_tasks():
   title = input('new tasks: ')
   description = input('tasks description: ')
   due_date = input('due date: ')
   status = input("'draft', 'pending', 'completed': ")

   return To_DO_List(
      title=title,
      description = description,
      due_date= due_date,
      status=status
   )


def view_all_tasks():
   data = load_file()
   all_tasks = []
   for tasks in data.tasks:
      result=(
         print('ID: ', tasks.id),
         print('Title: ', tasks.title),
         print('description: ', tasks.description),
         print('Status: ', tasks.status),
         print('Due Date: ', tasks.due_date),
         print('Date Created: ', tasks.date_created),
         print('='*60)
        )
      print('='*60)
      all_tasks.append(result)
   return all_tasks

def view_completed_tasks():
   data = load_file()
   for completed in data.tasks:
      if completed.status == 'completed':
         return completed
   return None

def view_pending_tasks():
   data = load_file()
   for completed in data.tasks:
      if completed.status == 'pending':
         return completed
   return None



def mark_task_completed(status, title):
   data  = load_file()
   for update in data.tasks:
      if update.title == title:
         update.status = status


         save_file(data)
         return True

   return False

def show_one_task(id):
   data = load_file()
   for datas in data.tasks:
      if datas.id == id:
         print('Title:', datas.title)
         print('Description:', datas.description)
         print('Date Created:', datas.date_created)
         print('Due Date:', datas.due_date)
         print('Status:', datas.status)

def update_tasks(task_id, what_to_update, new_update):
   datas = load_file()
   for data in datas.tasks:
      if data.id == task_id:
         if what_to_update == 'description':
            data.description = new_update

            save_file(datas)
            return 'data saved succesfully!'

         if what_to_update == 'status':
            data.status = new_update

            save_file(datas)


         if what_to_update == 'due date':
            data.due_date = new_update
            save_file(datas)


         if what_to_update == 'title':
            data.title = new_update
            save_file(datas)

   return False


def delete_task(id):
   datas = load_file()
   for data in datas.tasks:
      if data.id == id:
         datas.tasks.remove(data)

         save_file(datas)


"""


5. Mark a task as completed.
6. Update an existing task.
7. Delete a task.
8. Search for a task.
9. Save tasks to a JSON file.
10. Load existing tasks when the application starts.

"""
