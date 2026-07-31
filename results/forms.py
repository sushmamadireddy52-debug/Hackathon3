from django import forms


class HallTicketForm(forms.Form):
    hall_ticket = forms.CharField(
        max_length=50,
        label='Hall Ticket Number',
        widget=forms.TextInput(attrs={'placeholder': 'Enter your hall ticket number', 'autofocus': True})
    )
