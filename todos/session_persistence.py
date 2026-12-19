from uuid import uuid4

class SessionPersistence:
    def __init__(self, session):
        self.session = session
        if 'lists' not in self.session:
            self.session['lists'] = []

    def all_lists(self):
        return self.session['lists']

    def find_list(self, list_id):
        found = (lst for lst in self.session['lists'] if lst['id'] == list_id)
        return next(found, None)

    def create_new_list(self, title):
        lists = self.all_lists()
        lists.append({
            'id': str(uuid4()),
            'title': title,
            'todos': [],
        })
        self.session.modified = True

    def update_list_by_id(self, list_id, title):
        existing_list = self.find_list(list_id)
        if existing_list:
            existing_list['title'] = title
            self.session.modified = True

    def delete_list(self, list_id):
        for index, lst in enumerate(self.session['lists']):
            if lst['id'] == list_id:
                self.session['lists'].pop(index)
                self.session.modified = True
                break

    def create_new_todo(self, list_id, title):
        existing_list = self.find_list(list_id)

        existing_list['todos'].append({
            'id': str(uuid4()),
            'title': title,
            'completed': False,
        })
        self.session.modified = True

    def delete_todo_from_list(self, list_id, todo_id):
        existing_list = self.find_list(list_id)

        existing_list['todos'] = [todo for todo in existing_list['todos'] if todo['id'] != todo_id]
        self.session.modified = True

    def update_todo_status(self, list_id, todo_id, is_completed):
        existing_list = self.find_list(list_id)
        existing_todo = next(
                            todo for todo in existing_list['todos']
                            if todo['id'] == todo_id
                        )
        existing_todo['completed'] = is_completed

        self.session.modified = True

    def mark_all_todos_completed(self, list_id):
        existing_list = self.find_list(list_id)
        for todo in existing_list['todos']:
            todo['completed'] = True
        self.session.modified = True
