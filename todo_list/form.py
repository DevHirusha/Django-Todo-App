from django import forms
from .models import Todo


class TodoForm(forms.ModelForm):
    class Meta:
        model = Todo
        fields = ["title", "description"]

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
        }


class UpdateTodoForm(forms.ModelForm):
    class Meta:
        model = Todo
        fields = ["title", "description"]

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
        }
