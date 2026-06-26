# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define f = Character("ฟ้าใส", color="#3A84BE")
define k = Character("เคน", color="#FE0000")


# The game starts here.

label start:

    $ score = 0

    play music "Beautiful Days.mp3" fadeout 1
    scene bg school_hallway
    show fahsai normal
    with dissolve

    f "สวัสดี"
    k "ห๊ะ??"
    f "นายใช่เด็กใหม่รึเปล่า"
    k "แล้วเธอเป็นใคร?"
    f "ฉันก็เป็นเพื่อนห้องเดียวกันกับนายไง ป่ะไปห้องเรียนกันเดี๋ยวเราจะสายแล้ว"

label classroom:
    play music "Beautiful Days.mp3" fadeout 1
    scene bg classroom
    show fahsai normal

    k "นี่ๆ แล้วเธอรู้ได้ไงว่าฉันเป็นเด็กมาใหม่ในห้องนี้"
    f "ไม่บอก :p"
    k "อ้าวว อีนี่"
    f "ล้อเล่น5555555"
    menu:
        "...":
            $ score += 1
            jump classroom_1
        "นี่เธอเอาดีๆสรุปรู้ได้ไงว่าฉันเป็นเด็กมาใหม่ในห้องนี้ ไม่เล่นด้วย":
            $ score -= 1
            jump classroom_2

label classroom_1:
    f "อะๆ เดี่ยวบอกก็ได้"
    f "พอดีฉันเห็นบน board รายชื่อหน่ะ"
    f "แล้วมีรายชื่อมาเพิ่มหน่ะ"
    menu:
        "อาเค":
            jump classroom_3
        "งั้นแสดงว่าเธอก็รู้สินะว่าชื่อฉันชื่ออะไร":
            $ score += 1
            jump classroom_4

label classroom_2:
    f "เอ๋ ทำไมเป็นคนอย่างนี้อ่ะ ไม่คุยด้วยแล่วว T-T"
    jump trueend

label classroom_3:
    f "...."
    jump trueend

label classroom_4:
    f "ช่ายย แต่ฉันอยากให้นายแนะนำตัวเองหน้าชั้นเรียนมากกว่า"
    f "อีกเดี๋ยวก็ถึงเวลาเรียนแล้ว นายก็ต้องโดนครูไล่มาแนะนำตัวเองหน้าชั้นเรียนอยู่ดีนั้นแหละ"
    f "เดี๋ยวฉันจะรอฟังนะ ;)"
    # This ends the game.

label trueend:
    if score == 2:
        jump gend
    elif score == 1:
        jump nend
    else:
        jump bend
        
label gend:
    f "ดูเหมือนว่าฟ้าใสอยากสนิทกับเคนมากขึ้น แต่ก็ต้องรอตอนต่อไป(GOOD end)"
    jump end
label nend:
    f "ความสัมพันธ์ของเคนกับฟ้าก็ยังดูแปลกๆอยู่ แต่ก็ต้องรอตอนต่อไปว่าจะเกิดอะไรขึ้นต่อ(Normal end)"
    jump end
label bend:
    f "ฟ้าใสจะไม่คุยกับคุณอีกต่อไปด้วยเหตุผมบางอย่าง(BAD end)"
    jump end
label end:
    return
