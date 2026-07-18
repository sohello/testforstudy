$(function () {
    function bindSendCaptchaEvent() {
        $('#button-addon2').click(function (event) {
            let $this = $(this)
            let email = $('input[name="email"]').val()
            if (!email) {
                alert('请输入邮箱')
                return
            }
            $this.off('click')
            $.ajax({
                url: '/blog/captcha/?email=' + email,
                type: 'GET',
                success: function (response) {
                    if (response.code === 200) {
                        alert('验证码发送成功')
                    } else {
                        alert(response.msg)
                    }
                },
                error: function () {
                    alert('验证码发送失败')
                }
            })
            let countdown = 6
            $this.text(countdown + '秒后重新发送')
            countdown--
            let timer = setInterval(function () {
                if (countdown <= 0) {
                    $this.text('重新发送验证码')
                    clearInterval(timer)
                    bindSendCaptchaEvent()
                } else {
                    $this.text(countdown + '秒后重新发送')
                    countdown--
                }
            }, 1000)
        })
    }

    bindSendCaptchaEvent()
})
