from django.shortcuts import render, redirect

from .base_ctl import BaseCtl
from ..service.role_service import RoleService
from ..service.user_service import UserService
from ..utility.html_utility import HtmlUtility


class UserListCtl(BaseCtl):

    def preload(self, request):

        role_list = RoleService().search({})
        self.form['preload_list'] = role_list

        self.preload_data["role_select"] = HtmlUtility.get_list_from_beans(
            "roleId",
            self.form.get("role_id"),
            role_list
        )
        return self.preload_data

    def request_to_form(self, request):
        self.form['first_name'] = request.POST.get('firstName')
        self.form['role_id'] = int(request.POST.get('roleId', 0))

    def display(self, request, params={}):
        self.form['list'] = self.get_service().search(self.form)
        return render(request, self.get_template(), {"form": self.form, "preload_data": self.preload(request)})

    def submit(self, request, params={}):

        if request.POST['operation'] == "next":
            self.form['page_no'] = int(request.POST.get('pageNo'))
            self.form['page_no'] += 1

        if request.POST['operation'] == "previous":
            self.form['page_no'] = int(request.POST.get('pageNo'))
            self.form['page_no'] -= 1

        if request.POST['operation'] == "search":
            self.form['page_no'] = 1
            self.request_to_form(request)

        self.form['list'] = self.get_service().search(self.form)
        return render(request, self.get_template(), {"form": self.form, "preload_data": self.preload(request)})

    def get_service(self):
        return UserService()

    def get_template(self):
        return 'user_list.html'
