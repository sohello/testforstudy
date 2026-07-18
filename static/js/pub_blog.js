$(document).ready(function () {
    // 初始化 Quill 编辑器
    var quill = new Quill('#editor', {
        theme: 'snow',
        modules: {
            toolbar: [
                [{'header': [1, 2, 3, 4, 5, 6, false]}],
                [{'font': []}],
                [{'size': ['small', false, 'large', 'huge']}],
                ['bold', 'italic', 'underline', 'strike', 'code'],
                [{'color': []}, {'background': []}],
                [{'align': []}],
                [{'indent': '-1'}, {'indent': '+1'}],
                [{'list': 'ordered'}, {'list': 'bullet'}],
                [{'script': 'sub'}, {'script': 'super'}],
                ['blockquote', 'code-block'],
                ['link', 'image', 'video'],
                ['clean']
            ]
        },
        placeholder: '请输入内容...'
    });

    // 拦截表单提交
    $('#publish-btn').click(function (e) {
        e.preventDefault();

        var title = $('#title').val().trim();
        var category = $('#category').val();
        var content = quill.root.innerHTML.trim();

        if (!title) {
            alert('请输入博客标题！');
            return;
        }
        if (!content) {
            alert('请输入博客内容！');
            return;
        }

        $.ajax({
            url: $('#publish-btn').data('url'), // 从 HTML 获取 URL
            method: 'POST',
            data: {
                'title': title,
                'category': category,
                'content': content,
                'csrfmiddlewaretoken': $('input[name=csrfmiddlewaretoken]').val()
            },
            success: function (response) {
                if (response.code === 200) {
                    alert('发布成功！');
                    window.location.href = '/blog/' + response.data.blog_id + '/';
                } else {
                    alert('发布失败：' + response.msg);
                }
            },
            error: function (xhr) {
                console.error(xhr);
                alert('发布失败，服务器异常，请重试');
            }
        });
    });
});