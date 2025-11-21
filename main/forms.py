from django import forms

class ContactForm(forms.Form):
    fullname = forms.CharField(label='Full Name', max_length=100)
    email = forms.EmailField(label='Email Address')
    phone = forms.CharField(label='Phone Number', max_length=30, required=False)
    subject = forms.ChoiceField(
        choices=[
            ('order', 'Order Enquiry'),
            ('feedback', 'Feedback / Suggestion'),
            ('support', 'Customer Support'),
            ('other', 'Other')
        ]
    )
    message = forms.CharField(widget=forms.Textarea, label='Message')
