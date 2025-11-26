from django import forms
from tasks.models import *

#django Form
class TaskForm(forms.Form):
    title = forms.CharField(label="Task Title")
    description = forms.CharField(widget=forms.Textarea, label='Task Description')
    due_date = forms.DateField(widget=forms.SelectDateWidget)
    assigned_to = forms.MultipleChoiceField(widget=forms.CheckboxSelectMultiple, choices=[])

    def __init__(self, *args, **kwargs):
        employees = kwargs.pop('employees', [])
        super().__init__(*args, **kwargs)
        self.fields['assigned_to'].choices = [(emp.id, emp.name) for emp in employees]


#DJango Model Form
class TaskModelForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ['title', 'description', 'due_date', 'assigned_to']
        widgets = {
            'title': forms.TextInput(attrs={
                "class": "border border-red-400 w-full rounded-lg shadow-md mb-3 focus:border-blue-400 px-5","placeholder":"Enter Task Title"
            }),
            'due_date' : forms.SelectDateWidget(attrs={
                "class": "border border-red-400 rounded-lg shadow-md mb-3 focus:border-blue-400 px-5 py-2 bg-gray-100 text-center",
            }),
            'assigned_to' : forms.CheckboxSelectMultiple,
            'description' : forms.Textarea(attrs={
                "class": "border border-red-400 w-full rounded-lg shadow-md mb-3 focus:border-blue-400 px-5","placeholder":"Provide detailed Task information"
            }),
            
        }