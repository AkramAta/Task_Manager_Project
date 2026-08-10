from django import forms
from .models import Task


class TaskForm(forms.ModelForm):

    class Meta:

        model = Task

        fields = [
            "title",
            "description",
            "category",
            "tags",
            "due_date",
            "priority",
        ]

        widgets = {

            "title": forms.TextInput(
                attrs={
                    "class": "form-input",
                    "placeholder": "Enter task title"
                }
            ),

            "description": forms.Textarea(
                attrs={
                    "class": "form-input",
                    "placeholder": "Describe your task",
                    "rows": 5
                }
            ),

            "category": forms.Select(
                attrs={
                    "class": "form-input"
                }
            ),

            "tags": forms.SelectMultiple(
                attrs={
                    "class": "form-input",
                    "size": 4
                }
            ),

            "due_date": forms.DateInput(
                attrs={
                    "class": "form-input",
                    "type": "date"
                }
            ),

            "priority": forms.Select(
                attrs={
                    "class": "form-input"
                }
            ),
        }