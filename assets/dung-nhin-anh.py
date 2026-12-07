# -*- coding: utf-8 -*-
"""Dựng trò "Nhìn ảnh nói câu" (vòng xoay) cho HSK3 — mỗi bài một tệp tro-choi/bai-NN.html, ảnh nhúng sẵn.
Chép từ bộ dựng ON-TAP-HSK4 (03/12/2026), cùng khuôn assets/khuon-nhin-anh.html.

  python3 assets/dung-nhin-anh.py            → dựng cả 18 bài
  python3 assets/dung-nhin-anh.py 4 5        → chỉ dựng Bài 4, 5
  (cần Pillow — chạy bằng venv có Pillow)

Nguồn: web dạy học đã dựng `../WEB-DAY-HOC/bai-NN.html` (DATA + MEDIA): từ ★, ảnh dạy từ, câu hỏi “Nhìn ảnh” (anh_q),
câu mẫu (anh_d). Sửa câu/ảnh thì sửa web dạy học rồi dựng lại web trước.
Chỉ hiện tiếng Trung (như HSK4, cô dặn 28/11/2026): câu hỏi + 用「X」回答。 + câu mẫu; không pinyin, không dịch.
Trò bắt học viên dùng từ ★ trong câu trả lời, nên câu mẫu PHẢI chứa từ đó. Câu đáp trên web dạy học có lúc trả lời tự nhiên
mà không lặp lại từ (vd. 这个小区怎么样？— 环境很好…) → câu mẫu riêng cho trò này ở CAU_MAU bên dưới.
"""
import os, re, sys, json, base64, html, io
from PIL import Image

GOC = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))            # ON-TAP-HSK3
WEB = os.path.join(os.path.dirname(GOC), 'WEB-DAY-HOC')
KHUON = open(os.path.join(GOC, 'assets', 'khuon-nhin-anh.html'), encoding='utf-8').read()
esc = lambda s: html.escape(s or '', quote=False)
TONG_BAI = 18

# Câu mẫu có chứa từ ★ (câu đáp trên web dạy học không lặp lại từ). Khoá: (bài, từ). Chờ cô duyệt.
CAU_MAU = {
    (3, '小区'): '这个小区环境很好，楼也很高。',
    (4, '别的'): '有别的颜色，还有绿色和白色。',
    (5, '干'): '他在打电话，没干别的。',
    (5, '兴趣'): '他们的兴趣不一样，有的人喜欢读书，有的人喜欢打球。',
    (9, '得分'): '他们的得分不一样，一个得了二十分，一个得了二十五分。',
    (9, '世界'): '世界上我最想去法国。',
    (11, '会议'): '会议开始了，大家都在听她说。',
    (11, '解决'): '换一个新的手机，就能解决这个问题了。',
    (11, '请假'): '不能，她请假了，今天不去上班。',
    (12, '刚才'): '刚才下雨了，现在是大晴天。',
    (16, '周末'): '周末他们在家里一起玩。',
    (18, '节日'): '他们在过春节，春节是中国人最重要的节日。',
}

def nen_anh(data_url, rong=640):
    im = Image.open(io.BytesIO(base64.b64decode(data_url.split(',', 1)[1]))).convert('RGB')
    if im.width > rong: im = im.resize((rong, round(im.height * rong / im.width)), Image.LANCZOS)
    b = io.BytesIO(); im.save(b, 'JPEG', quality=74, optimize=True, progressive=True)
    return 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode()

def dung(n):
    s = open(os.path.join(WEB, 'bai-%02d.html' % n), encoding='utf-8').read()
    D, _ = json.JSONDecoder().raw_decode(s[s.find('{', s.find('const DATA =')):])
    M, _ = json.JSONDecoder().raw_decode(s[s.find('{', s.find('const MEDIA')):])
    han = re.search(r'<title>HSK3 · Bài \d+ · ([^<]+)</title>', s).group(1)
    tu = [w for t in D['tram'] for w in t['tu'] if w.get('sao')]
    NH = []
    for w in tu:
        assert w.get('anh_ppt') and w['anh_ppt'] in M, 'Bài %d: %s chưa có ảnh' % (n, w['w'])
        mau = CAU_MAU.get((n, w['w']), w['anh_d'])
        assert w['w'] in mau, 'Bài %d: câu mẫu của %s không chứa từ — thêm vào CAU_MAU' % (n, w['w'])
        NH.append(dict(
            ch=w['w'], cat='', img=nen_anh(M[w['anh_ppt']]),
            task='<b>%s</b><span class="yeu-cau">用「<b class="zh">%s</b>」回答。</span>' % (esc(w['anh_q']), esc(w['w'])),
            mau=[[mau]], note=''))
    het = 'Cả %d từ trọng tâm của Bài %d đều nói được thành câu rồi.' % (len(NH), n) + (' Sang Bài %d được đấy!' % (n + 1) if n < TONG_BAI else ' Hết sách 3 rồi đấy!')
    key = 'hsk3-nhin-anh-noi-cau-bai%d' % n
    out = (KHUON.replace('__NH__', json.dumps(NH, ensure_ascii=False)).replace('__HAN__', esc(han)).replace('__KEY__', key)
                 .replace('__TONG__', str(len(NH))).replace('__SO__', str(n)).replace('__HET__', het))
    p = os.path.join(GOC, 'tro-choi', 'bai-%02d.html' % n)
    open(p, 'w', encoding='utf-8').write(out)
    print('Bài %2d 《%s》 · %d từ · %.0f KB' % (n, han, len(NH), os.path.getsize(p) / 1024))

for n in ([int(x) for x in sys.argv[1:]] or range(1, TONG_BAI + 1)):
    dung(n)
