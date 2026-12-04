# AE Recreate: learn After Effects by rebuilding a video you like, with Claude

*(Tiếng Việt ở bên dưới.)*

Give Claude a short video you admire. Claude measures it frame by frame, writes down every layer and
keyframe, and rebuilds it as an After Effects project you can open, take apart and practise on.

![Left: the reference video. Right: the same scene rebuilt in After Effects.](docs/demo.gif)

*One 4.8-second scene of the author's own video, rebuilt with this skill. Text, lines and all motion
are rebuilt as editable layers. The background, the three avatars and the white card are stills cut
from the reference, and the soft blur on fades is not rebuilt.*

## What you need

- **Claude that can run commands on your computer**: Claude Code, or the Code tab of the Claude
  desktop app. The normal chat at claude.ai cannot control After Effects.
- **After Effects**, open. Run so far on After Effects 2026 on a Mac. Windows is untested.
- **The video as a file on your computer** (mp4 or mov). Claude does not download videos from
  TikTok, Instagram, YouTube or other sites: save it yourself first.
- **ffmpeg** and **Python 3**. If you do not have them, Claude will tell you how to install them.
- Optional: Figma (for a drawn storyboard). Without it you get the storyboard as a text file.

## Install

1. Download this repository (green **Code** button > **Download ZIP**, then unzip) or `git clone` it.
   Name the folder `ae-recreate`.
2. Move it into your Claude skills folder: `~/.claude/skills/ae-recreate` (create `skills` if it is missing).
   Or keep it anywhere and tell Claude where it is.
3. In After Effects: Settings > Scripting & Expressions > turn on
   **Allow Scripts to Write Files and Access Network**.

## Start

Open After Effects with a new, empty project. Then tell Claude:

> Follow the ae-recreate skill. Here is the video: [path to the file]. My goal is to learn how to edit this video in After Effects.

Claude will ask before running commands. Read each request and
approve the ones you are happy with. Then it works scene by scene and shows you comparison images.

When the rebuild is done, say: **"Teach me scene 1."** Claude walks you through the layers, makes a
practice copy with the keyframes removed, and grades your keyframes when you are done.

## What to expect, honestly

- It rebuilds the **edit**: layout, timing, text, shapes, camera moves. People, screen recordings and
  b-roll become still stand-ins. Fonts are replaced unless you have the originals.
- A video that is mostly filmed footage (music video, vlog, film) cannot be rebuilt. For those you
  get a **cut-rhythm timeline**: the video cut into one layer per shot, with notes on each transition.
- A whole short video takes hours, not a minute. Each scene takes a few rounds of compare and fix.
- Best on short videos (under about 60 seconds) made of text, shapes, panels and simple camera moves.
- It has been run on only five videos so far, all by its author on one Mac. You may hit errors on yours. `references/pitfalls.md`
  lists the ones already met.
- **Study only.** The reference video belongs to its creator. Rebuild it to learn, then publish
  your own version with your own footage, words and brand.
- It saves only the After Effects project it created in your project folder. If you build into a
  project of your own, save that one yourself (Cmd/Ctrl+S).

## License and names

MIT license, see `LICENSE`. This is an independent project. It is not affiliated with, endorsed by
or sponsored by Adobe or Anthropic. After Effects is a trademark of Adobe. Claude is a trademark of
Anthropic.

---

# AE Recreate: học After Effects bằng cách dựng lại video bạn thích, cùng Claude

Bạn đưa cho Claude một video ngắn mà bạn thích. Claude đo từng frame, ghi lại mọi layer và keyframe,
rồi dựng lại thành một project After Effects để bạn mở ra, bóc tách và luyện tập.

*Hình động ở đầu trang: một cảnh dài 4,8 giây trong video của chính tác giả, dựng lại bằng skill này.
Chữ, đường kẻ và mọi chuyển động được dựng lại thành layer chỉnh sửa được. Nền, ba avatar và thẻ trắng
là ảnh tĩnh cắt từ video mẫu, còn hiệu ứng mờ nhẹ khi hiện và ẩn thì chưa dựng lại.*

## Bạn cần gì

- **Claude chạy được lệnh trên máy bạn**: Claude Code, hoặc tab Code trong ứng dụng Claude trên máy
  tính. Khung chat thường ở claude.ai không điều khiển được After Effects.
- **After Effects**, đang mở. Bộ này mới được chạy trên After Effects 2026, máy Mac. Windows chưa thử.
- **Video là một file trên máy bạn** (mp4 hoặc mov). Claude không tải video từ TikTok, Instagram,
  YouTube hay trang nào khác: bạn tự lưu video về trước.
- **ffmpeg** và **Python 3**. Nếu chưa có, Claude sẽ chỉ bạn cách cài.
- Tuỳ chọn: Figma (để có storyboard vẽ hình). Không có thì storyboard là file chữ.

## Cài đặt

1. Tải repository này về (nút **Code** màu xanh > **Download ZIP**, rồi giải nén) hoặc `git clone`.
   Đặt tên thư mục là `ae-recreate`.
2. Chuyển nó vào thư mục skill của Claude: `~/.claude/skills/ae-recreate` (chưa có thư mục `skills`
   thì tạo). Hoặc để ở đâu cũng được rồi nói cho Claude biết đường dẫn.
3. Trong After Effects: Settings > Scripting & Expressions > bật
   **Allow Scripts to Write Files and Access Network**.

## Bắt đầu

Mở After Effects với một project mới, trống. Rồi nói với Claude:

> Hãy làm theo skill ae-recreate. Đây là video: [đường dẫn tới file]. Mục tiêu là giúp tôi học edit video này trong After Effects.

Claude sẽ hỏi trước khi chạy lệnh. Bạn đọc từng yêu cầu rồi đồng ý với những
cái bạn thấy ổn. Sau đó Claude làm từng cảnh và gửi ảnh so sánh cho bạn xem.

Khi dựng xong, bạn nói: **"Dạy tôi cảnh 1."** Claude giải thích từng layer, tạo một bản luyện tập đã
xoá hết keyframe, rồi chấm keyframe của bạn khi bạn làm xong.

## Nói thật để bạn không hụt hẫng

- Bộ này dựng lại **phần edit**: bố cục, nhịp, chữ, hình vẽ, chuyển động máy. Người, quay màn hình và
  b-roll được thay bằng ảnh tĩnh. Font được thay bằng font gần giống, trừ khi bạn có font gốc.
- Video chủ yếu là cảnh quay thật (MV, vlog, phim) thì không dựng lại được. Với loại này bạn nhận
  một **timeline nhịp cắt**: video được cắt thành mỗi cảnh một layer, có ghi chú kiểu chuyển cảnh.
- Dựng xong một video ngắn mất vài tiếng, không phải một phút. Mỗi cảnh cần vài vòng so sánh và sửa.
- Hợp nhất với video ngắn (dưới khoảng 60 giây) làm từ chữ, hình, khung và chuyển động máy đơn giản.
- Bộ này mới chạy trên năm video, đều do tác giả chạy trên một máy Mac. Video của bạn có thể gặp lỗi. Các lỗi đã gặp nằm trong
  `references/pitfalls.md`.
- **Chỉ để học.** Video mẫu là của người làm ra nó. Bạn dựng lại để học, rồi đăng bản của riêng bạn
  với footage, lời và thương hiệu của bạn.
- Bộ này chỉ tự lưu project After Effects do nó tạo trong thư mục dự án của bạn. Nếu bạn dựng vào
  một project riêng của bạn thì bạn tự lưu (Cmd/Ctrl+S).

## Giấy phép và tên thương hiệu

Giấy phép MIT, xem file `LICENSE`. Đây là dự án độc lập, không liên kết với Adobe hay Anthropic và
không được hai công ty này bảo trợ. After Effects là thương hiệu của Adobe. Claude là thương hiệu
của Anthropic.
