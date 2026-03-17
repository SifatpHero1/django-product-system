from django import forms
from .models import Product


class ProductUploadForm(forms.Form):
    """Form for uploading Excel file with products."""
    excel_file = forms.FileField(
        label='Select Excel File',
        help_text='Upload .xlsx file with columns: Product ID, Name, Category, Price, Quantity',
        widget=forms.ClearableFileInput(attrs={
            'accept': '.xlsx',
            'class': 'form-control',
        })
    )


class ProductSearchForm(forms.Form):
    """Form for filtering/searching approved products."""
    query = forms.CharField(
        label='Search',
        required=False,
        widget=forms.TextInput(attrs={
            'placeholder': 'Search by name or category',
            'class': 'form-control',
        })
    )
    start_date = forms.DateField(
        label='Start Date',
        required=False,
        widget=forms.DateInput(attrs={
            'type': 'date',
            'class': 'form-control',
        })
    )
    end_date = forms.DateField(
        label='End Date',
        required=False,
        widget=forms.DateInput(attrs={
            'type': 'date',
            'class': 'form-control',
        })
    )
    per_page = forms.ChoiceField(
        label='Per Page',
        required=False,
        choices=[
            (5, '5 per page'),
            (10, '10 per page'),
            (25, '25 per page'),
            (50, '50 per page'),
            (100, '100 per page'),
        ],
        widget=forms.Select(attrs={'class': 'form-control'})
    )
