from django import forms
from .models import News, Category

class NewsForm(forms.ModelForm):
    # 既存カテゴリの中から選べるようにする（ただし空もOK）
    existing_category = forms.ModelChoiceField(
        label='既存カテゴリから選択',
        queryset=Category.objects.all(),
        required=False,
        widget=forms.Select(attrs={'class': 'form-select'})
    )

    # 新しいカテゴリを自分で入力できるようにする欄
    new_category = forms.CharField(
        label='新しいカテゴリ名',
        max_length=50,
        required=False,
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': '新しいカテゴリを追加したい場合はこちら'})
    )
    def clean(self):
        cleaned_data = super().clean()
        existing = cleaned_data.get('existing_category')
        new = cleaned_data.get('new_category')

        # どっちも未入力 → エラー
        if not existing and not new:
            raise forms.ValidationError(
                "既存カテゴリを選択するか、新しいカテゴリを入力してください。"
            )

        # 両方入力 → エラー
        if existing and new:
            raise forms.ValidationError(
                "既存カテゴリと新規カテゴリの両方は入力できません。どちらか1つにしてください。"
            )

        return cleaned_data


    class Meta:
        model = News
        fields = ['title', 'content', 'image', 'existing_category', 'new_category']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'content': forms.Textarea(attrs={'class': 'form-control'}),
        }

    def save(self, commit=True):
        instance = super().save(commit=False)

        # まず新しいカテゴリ欄をチェック
        new_cat = self.cleaned_data.get('new_category', '').strip()
        selected_cat = self.cleaned_data.get('existing_category')

        if new_cat:
            # 新しいカテゴリが入力されていたら、それを使う（なければ作成）
            category, created = Category.objects.get_or_create(name=new_cat)
        elif selected_cat:
            # 新しいカテゴリが空なら、既存の選択を使用
            category = selected_cat
        else:
            # 両方空の場合はNone（カテゴリ未設定）
            category = None

        instance.category = category

        if commit:
            instance.save()
        return instance
    
    
