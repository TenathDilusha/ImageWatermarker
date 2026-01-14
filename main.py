from PIL import Image, ImageDraw, ImageFont

def create_watermark(file, water_mark):
    with Image.open(file).convert("RGBA") as base:
        txt = Image.new("RGBA", base.size, (255, 255, 255, 0))
        fnt = ImageFont.truetype("arial.ttf", 40)
        d = ImageDraw.Draw(txt)


        bbox = d.textbbox((0, 0), water_mark, font=fnt)
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]

        x = base.width - text_width - 10
        y = base.height - text_height - 10

        d.text((x, y), water_mark, font=fnt, fill=(255, 255, 255, 128))

        out = Image.alpha_composite(base, txt)

        out.show()
        out.convert("RGB").save("watered.jpg")

#add your file name here
create_watermark(file="spark.png", water_mark="")