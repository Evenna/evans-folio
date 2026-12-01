import base64, json, sys, urllib.request, os

KEY = "FQNQH52HYxoJyyY199qzIx8L#3639"
URL = "http://v2.open.venus.oa.com/llmproxy/v1/chat/completions"

def ask(path, prompt, max_tokens=700):
    img = base64.b64encode(open(path, "rb").read()).decode()
    body = {"model": "claude-sonnet-4-6", "max_tokens": max_tokens, "messages": [{"role": "user", "content": [
        {"type": "text", "text": prompt},
        {"type": "image_url", "image_url": {"url": "data:image/" + ("jpeg" if path.lower().endswith((".jpg",".jpeg")) else "png") + ";base64," + img}}]}]}
    req = urllib.request.Request(URL, data=json.dumps(body).encode(),
        headers={"Content-Type": "application/json", "Authorization": "Bearer " + KEY})
    r = urllib.request.urlopen(req, timeout=180)
    return json.loads(r.read())["choices"][0]["message"]["content"]

if __name__ == "__main__":
    page = sys.argv[1]
    extra = sys.argv[2] if len(sys.argv) > 2 else ""
    p = page if os.path.exists(page) else f"/root/evans-folio/pv2/{page}.png"
    prompt = ("这是一张 A4 横版作品集单页截图（深色极简风、红色点缀）。请以排版总监视角检查：" +
              "1) 有没有元素重叠、被裁切、越出页面；2) 有没有明显的大块空白或不均衡；" +
              "3) 图片是否太暗看不清；4) 阅读顺序是否顺畅。" +
              "只指出具体问题并给出修改建议，200 字以内，中文。" + extra)
    print(ask(p, prompt))