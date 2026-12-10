from services.servies import create_new_tasks, delete_task, mark_task_completed, show_one_task, update_tasks, view_all_tasks, view_completed_tasks, view_pending_tasks
from storage.json_file import load_file, save_file


def main():

   print('='* 50)
   print('             TASK MENU ')
   print('='*50)
   print(
         " 1. Add a new task."
         "2. View all tasks."
         "3. View completed tasks."
         "4. View pending tasks."
         "5. Mark a task as completed."
         "6. View a particular Task"
         "7. Update an existing task."
         "8. Delete a task."
         "9. Search for a task."
         "10. Save tasks to a JSON file."
         "11. Load existing tasks when the application starts."
         "12. Exit"

   )

   while True:

      data = load_file()

      choice = input(' what do you want do:  ')
      if choice == '12':
         print ('GoodBye')
         print ('Thank you!!')
         break

      if choice == '1':
         new_data = create_new_tasks()

         data.tasks.append(new_data)

         save_file(data)
      elif choice == '2':
         view_all_tasks()

      elif choice =='3':
         data = view_completed_tasks()
         print(data)
      elif choice =='4':
         data = view_pending_tasks()
         print(data)
      elif choice =='5':
         title = input('enter the task title: ')
         status = input('update status: ')
         data = mark_task_completed(status, title)
         print(data)
      elif choice == '6':
            item = input('which item to update: ')
            show_one_task(item)
      elif choice == '7':
         data = view_all_tasks()
         task_id = input('task id to update: : ')

         what_to_update = input('status, description, title, due_date : ')
         new_update = input('new update: ')

         update_tasks(task_id, what_to_update, new_update)
      elif choice == '8':
         data = view_all_tasks()
         task_id = input('task id to delete: ')
         delete_task(task_id)















if __name__ == "__main__":
   main()
