#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
次世代 · 全息城市 — AI 提示词拼装器
Hologram City prompt builder by Xiaoyang Qin

按「场景 × 生物 × 时段」拼装符合本系列风格纪律的全息投影提示词：
冰青 485nm 体积光、投影比环境暗一档、真实城市光线污染投影。

用法:
    python prompt_builder.py --scene 老街 --creature 鲸鱼 --time 入夜
    python prompt_builder.py --scene 海湾 --creature 锦鲤 --time 深夜 --lang en
    python prompt_builder.py --list
"""

import argparse
import json

STYLE_CORE = {
    "zh": "冷工业加仿生美学，冰青色体积光，半透明全息投影，克制通透，投影亮度低于环境光一档",
    "en": "cold industrial meets biomimetic aesthetics, ice-cyan volumetric light, "
          "translucent hologram, restrained, never brighter than the environment",
}

SCENES = {
    "海湾": {"zh": "滨海城市天际线，玻璃幕墙高楼与跨海大桥，沙滩前景",
             "en": "coastal skyline with glass towers, sea bridge and beach foreground"},
    "老街": {"zh": "潮湿老街，骑楼、电线、招牌与石板路，行人撑伞",
             "en": "wet old street, arcade buildings, tangled wires, reflective stone pavement"},
    "江岸": {"zh": "江岸夜景，对岸楼群与江面倒影，滨江步道人群",
             "en": "riverfront at night, towers across the water, reflections, promenade crowd"},
    "广场": {"zh": "城市广场与地标建筑，人群聚集，节庆氛围",
             "en": "city plaza with landmark architecture, gathered crowd, festival mood"},
    "卧室": {"zh": "安静卧室，床头柜与微光，私密陪伴感",
             "en": "quiet bedroom, bedside table, intimate companion mood"},
}

CREATURES = {
    "锦鲤": {"zh": "一尾全息锦鲤，鳞片是细密体积光点阵，鳍尾以光丝拖曳衰减",
             "en": "a holographic koi, scales of fine volumetric light points, fins trailing as light filaments"},
    "鲸鱼": {"zh": "一头线框全息鲸鱼，投影光被环境切碎晕开",
             "en": "a wireframe holographic whale, projection sliced and softened by the environment"},
    "巨兽": {"zh": "百米级全息巨兽，探照灯束与体积光互相穿透",
             "en": "a hundred-meter holographic kaiju, searchlights intersecting volumetric light"},
    "伴侣": {"zh": "等身高半透明全息人形，诚实的光的身体，不假装真人",
             "en": "life-size translucent holographic figure, an honest body of light"},
    "广告层": {"zh": "楼体立面悬浮的半透明全息信息层",
             "en": "translucent holographic information layers floating off building facades"},
}

TIMES = {
    "白天": {"zh": "阴天漫射光，投影与天光同级", "en": "overcast diffuse daylight, hologram matched to sky brightness"},
    "黄昏": {"zh": "天光未尽，投影轮廓先于夜色浮现", "en": "dusk, hologram silhouette emerging before nightfall"},
    "入夜": {"zh": "雨夜微光，窗口暖光与投影冷光共存", "en": "rainy nightfall, warm windows against cold hologram light"},
    "深夜": {"zh": "深夜，投影是画面唯一的光源叙事", "en": "deep night, the hologram carries the light narrative"},
}

NEGATIVE = "neon cyberpunk, magenta glow, oversaturated, cartoon, anime, watermark, text artifacts, solid creature"


def build(scene: str, creature: str, time: str, lang: str = "zh") -> dict:
    parts = [SCENES[scene][lang], CREATURES[creature][lang], TIMES[time][lang], STYLE_CORE[lang]]
    tail = "写实摄影" if lang == "zh" else "photorealistic"
    return {
        "scene": scene, "creature": creature, "time": time, "lang": lang,
        "prompt": "，".join(parts) + "，" + tail if lang == "zh" else ", ".join(parts) + ", " + tail,
        "negative_prompt": NEGATIVE,
    }


def main() -> None:
    ap = argparse.ArgumentParser(description="全息城市提示词拼装器")
    ap.add_argument("--scene", choices=list(SCENES), default="海湾")
    ap.add_argument("--creature", choices=list(CREATURES), default="锦鲤")
    ap.add_argument("--time", choices=list(TIMES), default="深夜")
    ap.add_argument("--lang", choices=["zh", "en"], default="zh")
    ap.add_argument("--list", action="store_true", help="列出全部可选组合")
    args = ap.parse_args()

    if args.list:
        print(json.dumps({"scenes": list(SCENES), "creatures": list(CREATURES),
                          "times": list(TIMES)}, ensure_ascii=False, indent=2))
        return
    print(json.dumps(build(args.scene, args.creature, args.time, args.lang),
                     ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
