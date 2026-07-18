$(function () {
    const commentUrl = $("#publish-url").val();
    const csrfToken = $("#csrf-token").val();
    const username = $("#current-user").val();

    // 点击发表评论
    $("#comment-btn").click(function () {
        let content = $("#comment-content").val().trim();

        if (!content) {
            alert("评论内容不能为空！");
            return;
        }

        $.ajax({
            url: commentUrl,
            type: "POST",
            data: {
                content: content,
                csrfmiddlewaretoken: csrfToken
            },
            success: function () {
                // 清空输入框
                $("#comment-content").val("");
                let now = new Date();
                let year = now.getFullYear();
                let month = (now.getMonth() + 1).toString().padStart(2, '0');
                let day = now.getDate().toString().padStart(2, '0');
                let hour = now.getHours().toString().padStart(2, '0');
                let minute = now.getMinutes().toString().padStart(2, '0');
                let timeStr = `${year}年${month}月${day}日 ${hour}时${minute}分`;
                // 动态添加评论到页面
                let html = `
                <li class="list-group-item mb-2">
                    <div class="d-flex justify-content-between text-body-secondary">
                        <div class="user-info">
                            <img src="/static/images/kenandetectiveshengdanjie.jpg" class="rounded-circle" width="40" height="40">
                            <span class="ms-2">${username}</span>
                        </div>       
                        <div style="line-height:40px">${timeStr}</div>
                    </div>
                    <div class="mt-2">${content}</div>
                </li>`;

                $("#comment-list").prepend(html);

                // 评论数量 +1
                let count = parseInt($("#comment-count").text());
                $("#comment-count").text(count + 1);
            },
            error: function () {
                alert("评论失败，请登录后重试");
            }
        });
    });
});