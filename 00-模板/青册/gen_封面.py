# -*- coding: utf-8 -*-
"""风格 G · 青册 封面参数化生成器：2.3 米纸版 + 方版，输出单 HTML。

用法：
  python 00-模板/青册/gen_封面.py config.json
config.json 字段见文件末尾 __main__ 的 SAMPLE。
输出两个画板 id：#paper（900x383）、#sq（900x900）。

视觉签名：米纸 #F6F4F0 + 松绿 #33574B + 等宽标签 + 白底细线数据卡。
"""
import sys, io, json

TPL = '''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<style>
  * {{ box-sizing:border-box; margin:0; padding:0; }}
  body {{ background:#dedad2; font-family:-apple-system,"PingFang SC","Microsoft YaHei",sans-serif; }}
  .mono {{ font-family:Consolas,"Courier New",monospace; }}
  .board {{ position:relative; overflow:hidden; background:#F6F4F0; color:#1B1A18; }}
  .paper {{ width:900px; height:383px; }}
  .sq {{ width:900px; height:900px; }}
  .rule {{ height:2px; background:#33574B; }}
  .top {{ display:flex; align-items:center; gap:11px; padding:20px 34px 0; }}
  .dot {{ width:8px; height:8px; border-radius:50%; background:#33574B; flex:none; }}
  .desk {{ font-size:14px; font-weight:600; }}
  .kicker {{ font-size:11px; color:#7C766B; padding-left:11px; border-left:1px solid #E4DFD6; }}
  .pill {{ margin-left:auto; font-size:10.5px; color:#33574B; background:#EAF1ED;
           border:1px solid #D9E6DF; border-radius:999px; padding:3px 10px; }}
  .eyebrow {{ font-size:10.5px; letter-spacing:2.6px; color:#33574B; }}
  .h1 {{ font-size:37px; line-height:1.28; font-weight:600; letter-spacing:-1px; color:#1B1A18; }}
  .hl {{ color:#33574B; }}
  .sub {{ font-size:14.5px; color:#3D3A35; line-height:1.7; }}
  .card {{ background:#FFFFFF; border:1px solid #E4DFD6; border-radius:12px; }}
  .cardlbl {{ font-size:10px; letter-spacing:1.2px; color:#7C766B; }}
  .kw {{ display:inline-block; font-size:10.5px; color:#7C766B; background:#FFFFFF;
         border:1px solid #E4DFD6; border-radius:5px; padding:4px 10px; margin-right:7px; }}
  .data {{ display:flex; }}
  .dcell {{ flex:1; border-right:1px solid #EFEBE4; padding:0 14px; }}
  .dcell:last-child {{ border-right:0; }}
  .dn {{ font-size:21px; font-weight:600; color:#33574B; }}
  .dl {{ font-size:10.5px; color:#7C766B; margin-top:3px; }}
  .foot {{ font-size:10.5px; color:#A29B8E; letter-spacing:.4px; }}
  .chip {{ display:inline-block; font-size:10.5px; padding:3px 9px; border-radius:4px; }}
  .c-ok {{ background:#EAF1ED; color:#33574B; }}
  .c-run {{ background:#E9EFF5; color:#2E5471; }}
  .c-warn {{ background:#FBF1E1; color:#9C6320; }}
  .line {{ display:flex; align-items:center; gap:12px; padding:11px 0; border-bottom:1px solid #EFEBE4; }}
  .ln {{ font-size:11px; color:#33574B; width:24px; }}
  .lt {{ font-size:14px; color:#1B1A18; }}
</style>
</head>
<body>

<!-- 2.3 横版 -->
<div class="board paper" id="paper">
  <div class="top">
    <span class="dot"></span><span class="desk">{desk}</span>
    <span class="kicker mono">{kicker}</span>
    <span class="pill mono">{flash} · v1.0</span>
  </div>
  <div class="rule" style="margin-top:16px;"></div>

  <div style="display:flex;gap:30px;padding:30px 34px 0;">
    <div style="flex:1;min-width:0;">
      <p class="eyebrow mono" style="margin-bottom:13px;">{date} / {foot_sig}</p>
      <p class="h1">{title_main}<br><span class="hl">{title_hl}</span></p>
      <p class="sub" style="margin-top:14px;max-width:470px;">{sub}</p>
      <p style="margin-top:18px;">
        <span class="kw mono">{kw1}</span><span class="kw mono">{kw2}</span><span class="kw mono">{kw3}</span>
      </p>
    </div>
    <div class="card" style="width:274px;padding:18px 16px;align-self:flex-start;">
      <p class="cardlbl mono" style="margin-bottom:12px;">// KEY READINGS</p>
      <div class="data">
        <div class="dcell"><p class="dn mono">{m1_value}</p><p class="dl">{m1_label}</p></div>
        <div class="dcell"><p class="dn mono">{m2_value}</p><p class="dl">{m2_label}</p></div>
        <div class="dcell"><p class="dn mono">{m3_value}</p><p class="dl">{m3_label}</p></div>
      </div>
      <div style="border-top:1px solid #EFEBE4;margin-top:14px;padding-top:12px;">
        <p style="font-size:11.5px;color:#3D3A35;line-height:1.7;margin-bottom:7px;">{p_event}</p>
        <p style="font-size:11.5px;color:#3D3A35;line-height:1.7;margin-bottom:7px;">{p_conflict}</p>
        <p style="font-size:11.5px;color:#3D3A35;line-height:1.7;">{p_view}</p>
      </div>
    </div>
  </div>
  <p class="foot mono" style="position:absolute;left:34px;bottom:16px;">$ source: 据公开资料整理 · 口径与出处见正文 · 编辑部绘制</p>
</div>

<!-- 方版 1:1 -->
<div class="board sq" id="sq">
  <div class="top">
    <span class="dot"></span><span class="desk">{desk}</span>
    <span class="kicker mono">{kicker}</span>
    <span class="pill mono">{flash} · v1.0</span>
  </div>
  <div class="rule" style="margin-top:16px;"></div>

  <div style="padding:56px 50px 0;">
    <p class="eyebrow mono" style="margin-bottom:20px;">{date} / {foot_sig}</p>
    <p class="h1" style="font-size:52px;">{title_main}<br><span class="hl">{title_hl}</span></p>
    <p class="sub" style="margin-top:22px;font-size:16px;max-width:700px;">{sub}</p>
    <p style="margin-top:24px;">
      <span class="kw mono">{kw1}</span><span class="kw mono">{kw2}</span><span class="kw mono">{kw3}</span>
    </p>
  </div>

  <div class="card" style="margin:40px 50px 0;padding:24px 26px;">
    <p class="cardlbl mono" style="margin-bottom:18px;">// KEY READINGS</p>
    <div class="data">
      <div class="dcell"><p class="dn mono" style="font-size:30px;">{m1_value}</p><p class="dl">{m1_label}</p></div>
      <div class="dcell"><p class="dn mono" style="font-size:30px;">{m2_value}</p><p class="dl">{m2_label}</p></div>
      <div class="dcell"><p class="dn mono" style="font-size:30px;">{m3_value}</p><p class="dl">{m3_label}</p></div>
    </div>
  </div>

  <div style="margin:34px 50px 0;">
    <p class="cardlbl mono" style="margin-bottom:8px;">// 本期看点</p>
    <div class="line"><span class="ln mono">01</span><span class="lt">{p_event}</span></div>
    <div class="line"><span class="ln mono">02</span><span class="lt">{p_conflict}</span></div>
    <div class="line"><span class="ln mono">03</span><span class="lt">{p_view}</span></div>
  </div>

  <p class="foot mono" style="position:absolute;left:50px;bottom:24px;">$ source: 据公开资料整理 · 口径与出处见正文</p>
  <p class="foot mono" style="position:absolute;right:50px;bottom:24px;">NO. {flash} / MANUAL</p>
</div>

</body>
</html>
'''

SAMPLE = {
    "out": "封面.html",
    "title_main": "文档标题：",
    "title_hl": "可核查的判断",
    "sub": "一句话说清覆盖范围与边界，工程师口吻。",
    "date": "2026.12.13",
    "flash": "001",
    "kicker": "MANUAL / 对接指南",
    "desk": "文档名称",
    "foot_sig": "FACTS ≠ CLAIMS",
    "kw1": "契约", "kw2": "流程", "kw3": "自检",
    "m1_label": "step", "m1_value": "04",
    "m2_label": "state", "m2_value": "2xx",
    "m3_label": "limit", "m3_value": "100",
    "p_event": "先看边界，再动手接入",
    "p_conflict": "状态只认终态，不认受理回执",
    "p_view": "结论落到字段、路径与数值",
}

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("用法: python gen_封面.py config.json")
        raise SystemExit(1)
    cfg = json.load(io.open(sys.argv[1], encoding="utf-8"))
    merged = dict(SAMPLE)
    merged.update(cfg)
    out = merged.pop("out", "封面.html")
    io.open(out, "w", encoding="utf-8").write(TPL.format(**merged))
    print("written:", out)
