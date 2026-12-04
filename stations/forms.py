from django import forms


class RichTextForm(forms.Form):
    html = forms.CharField(
        label="Inhalt (HTML)",
        widget=forms.Textarea(attrs={"rows": 12}),
        error_messages={"required": "Gib einen Inhalt ein."},
    )
