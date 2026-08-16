from django import forms

from posts.models import Post, Category

class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ("title", "description", "image", "category")
        widgets = {
            'title': forms.TextInput(
                attrs={'class': 'form-control', 'placeholder': 'Введите заголовок'}
            ),
            'description': forms.Textarea(
                attrs={
                    'class': 'form-control', 'rows': 5, 'placeholder': 'Введите описание'
                }
            ),
            'image': forms.FileInput(
                attrs={
                    'class': 'form-control'
                }
            )
        }

    def clean_title(self) -> str:
        title = self.cleaned_data["title"]
        title += "#1"
        self.cleaned_data['title'] = title

        if title == "banned word":
            raise forms.ValidationError("this word is banned")

        return title

class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ['name']