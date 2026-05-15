import flet as ft

class ToDoList:
    def __init__(self, tasks : list, finished_tasks, active_tasks, textfield, page, categories):
        self.task_dict = {}
        self.new_task = ""
        self.finished_tasks = finished_tasks
        self.task_status = {}
        self.tasks = tasks
        self.categories = categories
        self.textfield = textfield
        self.page = page
        self.active_tasks = active_tasks
        self.counter = 0
        self.task_row = ft.Row()
    def add_task(self, e):
        self.counter += 1
        def changed(e):
            if task.value:
                if self.counter >= 0:
                    self.counter -= 1
                    self.active_tasks.value = f"Active tasks: {self.counter}"
            else:
                self.counter += 1
                self.active_tasks.value = f"Active tasks: {self.counter}"
            self.active_tasks.update()
        task = ft.Checkbox(label=self.textfield.value.upper(), on_change=changed)
        editing_textfield = ft.TextField(hint_text="New task!")

        if self.textfield.value != "" and self.textfield.value.upper() not in self.tasks:
            def update_task(e, window):
                for i in range(len(self.tasks)):
                    if self.tasks[i] == task.label and self.task_dict[task.label.upper()] == self.task_row:
                        self.task_dict.pop(task.label.upper())
                        self.tasks[i] = editing_textfield.value.upper()
                        self.task_dict[editing_textfield.value.upper()] = self.task_row
                        self.task_status[task.label.upper()] = task.value
                        task.label = editing_textfield.value.upper()
                self.page.close(window)
                self.page.update()

            def edit_task(e):
                alert_dlg = ft.AlertDialog(modal=True, title=ft.Text("Edit the chosen task:"),content=editing_textfield, actions=[ft.FloatingActionButton("Confirm", on_click=lambda e: update_task(e, alert_dlg), width=80, height=40)], actions_alignment=ft.MainAxisAlignment.END)
                self.page.open(alert_dlg)
            edit = ft.IconButton(icon=ft.Icons.EDIT, width=40, height=40, bgcolor='white', on_click=edit_task)

            def remove_task(e, task=task):
                self.page.remove(self.task_dict[task.label.upper()])
                self.task_dict.pop(task.label.upper())
                self.task_status.pop(task.label.upper(), 0)
                self.tasks.remove(task.label.upper())
                print(self.tasks)
                print(self.task_dict)
                if self.counter > 0:
                    self.counter -= 1
                self.active_tasks.value = f"Active tasks: {self.counter}"
                self.active_tasks.update()
                self.page.update()

            def navbar_change(e):
                for t in self.task_dict.values():
                    checkbox = t.controls[0]
                    if self.categories.selected_index == 0:
                        t.visible = True
                    elif self.categories.selected_index == 1:
                        t.visible = checkbox.value is True
                    elif self.categories.selected_index == 2 :
                        t.visible = checkbox.value is False
                self.page.update()

            self.categories.on_change = navbar_change
            self.active_tasks.update()
            self.page.update()
            remove = ft.IconButton(icon=ft.Icons.DELETE, width=40, height=40, on_click=remove_task)
            self.task_row = ft.Row(controls=[task, edit, remove], spacing=10)
            self.page.add(self.task_row)
            self.tasks.append(self.textfield.value.upper())
            self.task_status[task.label.upper()] = task.value
            print(self.task_status)
            print(self.tasks)
            self.task_dict[self.textfield.value.upper()] = self.task_row
            print(self.task_dict)
            self.active_tasks.value = f"Active tasks: {self.counter}"
            self.active_tasks.update()
            self.page.update()
def main(page: ft.Page):
    page.window.title = "To-Do List"
    to_do = []
    finished_tasks = 0

    page.window.width = 480
    page.window.height = 480
    counter = 0
    page.window.resizable = False
    page.window.expand = False
    value_text = ""
    entry = ft.TextField(hint_text="What are you planning on doing today?", value=value_text, width=370)
    active_label = ft.Text()
    task_categories = ft.NavigationBar(destinations=[ft.NavigationBarDestination(icon=ft.icons.COPY, label="Tasks"),
                                                     ft.NavigationBarDestination(icon=ft.icons.CHECK,
                                                                                 label="Finished tasks"),
                                                     ft.NavigationBarDestination(icon=ft.icons.PENDING,
                                                                                 label="Pending tasks")])
    todo = ToDoList(to_do, finished_tasks, active_label, entry, page, task_categories)
    active_label.value = f"Active tasks: {todo.counter}"
    add_button = ft.FloatingActionButton(icon=ft.Icons.ADD, on_click=todo.add_task)
    view = ft.Row(controls=[entry,add_button], spacing=10)
    page.add(view)
    page.add(active_label)
    page.add(task_categories)
    page.update()



ft.app(main)