from django.views.generic import ListView, DetailView, CreateView
from django.urls import reverse_lazy
from .models import News, Category
from .forms import NewsForm
from django.views.generic import FormView
from django.contrib import messages
from .contact import ContactForm
from django.core.mail import EmailMessage
from django.contrib.auth.mixins import LoginRequiredMixin,UserPassesTestMixin
from django.views.generic import UpdateView, DeleteView


# ニュース投稿ビュー
from django.views.generic import CreateView
from django.urls import reverse_lazy
from .models import News
from .forms import NewsForm

class NewsCreateView(CreateView):
    # 使用するモデルとフォームを指定
    model = News
    form_class = NewsForm
    template_name = 'newsapp/news_create.html'

    # 投稿後にリダイレクトするURL
    success_url = reverse_lazy('newsapp:index')

    # 投稿時にログイン中ユーザーを自動的に author に設定
    def form_valid(self, form):
        # 投稿者を現在ログインしているユーザーに設定
        form.instance.author = self.request.user

        # clean_category() の処理後に通常の保存処理を実行
        return super().form_valid(form)



# ニュース一覧ビュー
class NewsListView(ListView):
    model = News
    template_name = 'newsapp/index.html'
    context_object_name = 'news_items'
    ordering = ['-created_at']
    paginate_by=6

    def get_queryset(self):
        # URLにカテゴリ名が指定されていたらフィルタ
        qs = super().get_queryset()
        category_name = self.kwargs.get('name')
        if category_name:
            qs = qs.filter(category__name=category_name)
        return qs

    def get_context_data(self, **kwargs):
        # カテゴリ一覧をテンプレートに渡す（ナビゲーションなどで使用）
        context = super().get_context_data(**kwargs)
        context['categories'] = Category.objects.all()
        context['selected_category'] = self.kwargs.get('name')  # 選択中カテゴリ名
        return context


# ニュース詳細ビュー
class NewsDetailView(DetailView):
    model = News
    template_name = 'newsapp/news_detail.html'
    context_object_name = 'news'

   
class ContactView(FormView):
    template_name="newsapp/contact.html"

    form_class=ContactForm

    success_url=reverse_lazy('newsapp:contact')

    def form_valid(self, form):

        name=form.cleaned_data["name"]
        email=form.cleaned_data["email"]
        title=form.cleaned_data["title"]
        message=form.cleaned_data["message"]

        subject="お問い合わせ: {}".format(title)

        message=\
        "送信者名: {0}\nメールアドレス:{1}\n タイトル:{2}\n メッセージ:\n{3}"\
        .format(name,email,title,message)

        from_email="kmm2559337@stu.o-hara.ac.jp"
        to_list=["kmm2559337@stu.o-hara.ac.jp"]
        message=EmailMessage(subject=subject,
                             body=message,
                             from_email=from_email,
                             to=to_list,
                             )
        
        message.send()


        messages.success(self.request,"お問い合わせは正常に送信されました。")
        
        return super().form_valid(form)

class MyPageView(LoginRequiredMixin, ListView):
    model = News
    template_name = 'newsapp/mypage.html'
    context_object_name = 'my_news'
    ordering = ['-created_at']
    paginate_by=6

    def get_queryset(self):
        # ログインユーザーの投稿だけ返す
        return News.objects.filter(author=self.request.user)
        

class NewsUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = News
    fields = ['title', 'content', 'image', 'category']
    template_name = 'newsapp/news_edit.html'

    def get_success_url(self):
        return reverse_lazy('newsapp:mypage')

    def test_func(self):
        # 投稿の作者だけが編集できる
        news = self.get_object()
        return self.request.user == news.author
    

class NewsDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = News
    template_name = 'newsapp/news_delete.html'
    success_url = reverse_lazy('newsapp:mypage')

    def test_func(self):
        news = self.get_object()
        return self.request.user == news.author

# Create your views here.


