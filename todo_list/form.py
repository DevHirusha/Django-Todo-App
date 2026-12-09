from django import forms
from .models import Todo


class TodoForm(forms.ModelForm):
    class Meta:
        model = Todo
        fields = ["title", "description", "start_time", "end_time"]

        widgets = {
            "title": forms.TextInput(
                attrs={
                    "placeholder": "Enter task title...",
                }
            ),
            "description": forms.Textarea(
                attrs={
                    "placeholder": "Enter task description...",
                    "rows": 4,
                }
            ),
            "start_time": forms.TimeInput(
                attrs={
                    "type": "time",
                }
            ),
            "end_time": forms.TimeInput(
                attrs={
                    "type": "time",
                }
            ),
        }


class UpdateTodoForm(forms.ModelForm):
    class Meta:
        model = Todo
        fields = ["title", "description", "start_time", "end_time"]

        widgets = {
            "title": forms.TextInput(
                attrs={
                    "placeholder": "Update task title...",
                }
            ),
            "description": forms.Textarea(
                attrs={
                    "placeholder": "Update task description...",
                    "rows": 4,
                }
            ),
            "start_time": forms.TimeInput(
                attrs={
                    "type": "time",
                }
            ),
            "end_time": forms.TimeInput(
                attrs={
                    "type": "time",
                }
            ),
        }
