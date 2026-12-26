from django.test import TestCase
from django.contrib.auth.models import User
from django.urls import reverse
from .models import Blog, Comment


class BlogAccessTests(TestCase):
    def setUp(self):
        self.author = User.objects.create_user(username='author', password='test-password')
        self.other_user = User.objects.create_user(username='other', password='test-password')
        self.blog = Blog.objects.create(
            title='A post',
            content='Post content',
            author=self.author,
        )

    def test_anonymous_users_must_log_in_to_manage_posts_or_comment(self):
        edit_response = self.client.get(reverse('filmapp:edit_blog', args=[self.blog.pk]))
        delete_response = self.client.post(reverse('filmapp:delete_blog', args=[self.blog.pk]))
        comment_response = self.client.post(
            reverse('filmapp:add_comment', args=[self.blog.pk]),
            {'text': 'A comment'},
        )

        self.assertRedirects(edit_response, f'/login/?next=/blog/{self.blog.pk}/edit/')
        self.assertRedirects(delete_response, f'/login/?next=/blog/{self.blog.pk}/delete/')
        self.assertRedirects(comment_response, f'/login/?next=/blog/{self.blog.pk}/comment/')
        self.assertTrue(Blog.objects.filter(pk=self.blog.pk).exists())
        self.assertEqual(Comment.objects.count(), 0)

    def test_only_the_author_can_edit_or_delete_a_post(self):
        self.client.force_login(self.other_user)

        edit_response = self.client.get(reverse('filmapp:edit_blog', args=[self.blog.pk]))
        delete_response = self.client.post(reverse('filmapp:delete_blog', args=[self.blog.pk]))

        self.assertEqual(edit_response.status_code, 403)
        self.assertEqual(delete_response.status_code, 403)
        self.assertTrue(Blog.objects.filter(pk=self.blog.pk).exists())

    def test_author_can_edit_and_delete_their_post(self):
        self.client.force_login(self.author)

        edit_response = self.client.get(reverse('filmapp:edit_blog', args=[self.blog.pk]))
        delete_response = self.client.post(reverse('filmapp:delete_blog', args=[self.blog.pk]))

        self.assertEqual(edit_response.status_code, 200)
        self.assertRedirects(delete_response, reverse('filmapp:home'))
        self.assertFalse(Blog.objects.filter(pk=self.blog.pk).exists())

    def test_authenticated_user_can_comment(self):
        self.client.force_login(self.other_user)

        response = self.client.post(
            reverse('filmapp:add_comment', args=[self.blog.pk]),
            {'text': 'A comment'},
        )

        self.assertRedirects(response, reverse('filmapp:blog_details', args=[self.blog.pk]))
        comment = Comment.objects.get()
        self.assertEqual(comment.user, self.other_user)
        self.assertEqual(comment.blog, self.blog)
