label day341_yoichige:
    $ day = timeline_day42
    $ day_num = "Day 42"
    $ time = timeline_timeday
    $ location = location_office
    show screen location
    show screen timeline
    show screen quick_menu
    emp "Two weeks later… "
    scene bg_office_day with fade
    play music outdoors loop
    play bgsound birds loop

    show yoshinori_casual at left2
    show yoshinori talking1 at left2
    show yoichi_casual at right2
    show yoichi annoyed1 at right2
    voice audio.yoshinori_v_gratitude1
    yo "Thanks for helping me file these papers, Yoichi. "
    yo "You’ve been so helpful in the last few months~ Keitaro must be so proud of you! "

    voice audio.yoichi_v_conjunction1a1
    yi "W-Well, I guess it’s not so bad to help out every once in a while… B-But I’m only doing it to show everyone that I can be responsible too!"

    show yoshinori laugh2 at left2
    voice audio.yoshinori_v_laugh1
    yo "Haha, of course, Yoichi~ Now that we’re all finished here, let’s go and get a treat- "

    play sound phone
    show yoshinori surprised1 at left2
    yo "Oh, one second, Yoichi. Let me just get this."

    play sound phonebutton
    show yoshinori thinking1 at left2
    voice audio.yoshinori_v_thinking2
    yo "Hello?"
    k "Hello, Scoutmaster Yoshi! It’s me, Keitaro!"

    voice audio.yoshinori_v_keitaro1
    yo "Oh, Keitaro! What can I do for you—"

    show yoichi_casual at left2
    show yoichi angry3 at left2
    with move

    show yoichi_casual at right2
    show yoichi angry3 at right2
    with move

    show yoshinori angry2 at left2
    voice audio.yoshinori_v_yoichi5
    yo "Y-Yoichi…!"

    show yoichi talking1 at right2
    voice audio.yoichi_v_hey1
    yi "Hey, Keitaro! What took you so long to call?! I missed you so much! "
    k "Haha, I’ve only been gone for a week, Yoichi! And I’ve been calling you every day, you know."
    k "I’m sorry I haven’t been able to visit, though… School’s just started, and I’ve been so busy already."

    show yoichi annoyed4 at right2
    voice audio.yoichi_v_annoyed5b1
    yi "Ugh, school sounds awful… Thank god I don’t have to go to one."
    k "Well, the reason I’m calling is that I don’t have school on the weekends so… I’m coming to visit!"

    show yoichi excited1 at right2
    voice audio.yoichi_v_what3
    yi "WHAT?! REALLY??!"

    k "O-Ow, Y-Yoichi… Don’t scream on the phone…"
    k "A-Anyway, I just wanted to call and make sure that Scoutmaster Yoshi was alright with the camp having visitors during the off season."

    show yoichi playful1 at right2
    voice audio.yoichi_v_hah2
    yi "Hah! Of course he is, and even if he wasn’t, I’d just sneak you in!"

    show yoshinori surprised1 at left2
    voice audio.yoshinori_v_annoyed4c1
    yo "Err… I’m right here, Yoichi."
    k "Haha, alright, Yoichi. I’ll be over in about an hour or so~ "

    show yoichi talking2 at right2
    voice audio.yoichi_v_rush1
    yi "Okay, Keitaro! Hurry up! "
    k "Don’t worry. I will! See you soon!"

    play sound phonebutton
    show yoshinori confused3 at left2
    voice audio.yoshinori_v_confused4a
    yo "What did he say?"

    show yoichi excited1 at right2
    voice audio.yoichi_v_hah1
    yi "Keitaro’s coming to visit later today! It’s about time!"

    show yoshinori amazed1 at left2
    voice audio.yoshinori_v_surprised4a
    yo "Oh, that’s great! We can save that ice cream treat for when he gets here then!"
    yo "Maybe you should go and get the puppies? I’m sure Keitaro would love to see them!"

    show yoichi talking2 at right2

    yi "Oh, yeah! They’ve already grown so much in just two weeks!"

    voice audio.yoichi_v_agree8b2
    yi "Alright! I’m outta here – I gotta get ‘em ready!"

    hide yoichi_casual
    hide yoichi talking2
    with dissolve

    show yoshinori compassion1 at left2
    voice audio.yoshinori_v_compassion4b
    yo "Aww, Yoichi… Look how much you’ve changed."

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    $ location = location_entrance
    show screen location
    show screen timeline
    show screen quick_menu
    scene bg_entrance_day with fade
    play music outdoors loop
    play bgsound birds loop

    show yoichi2_casual at center
    show yoichi2 annoyed1 at center
    voice audio.yoichi_v_annoyed5b1
    yi "Ugh… Hurry up already, Keitaro!!"

    play sound busdoor
    show yoichi2_casual at left2
    show yoichi2 annoyed1 at left2
    with move

    show keitaro_school at right2
    show keitaro talking1 at right2
    with dissolve

    voice audio.keitaro_v_yoichi7
    k "Yoichi!"

    show yoichi2 angry1 at left2
    voice audio.yoichi_v_apology5
    yi "What took you so long?! I’ve been waiting here for hours!"

    show keitaro laugh1 at right2
    voice audio.keitaro_v_laugh1
    k "Hehe, it’s only been about twenty minutes since we talked on the phone, Yoichi…"

    show yoichi2 pout1 at left2
    voice audio.yoichi_v_apology5
    yi "Hmph! It still seemed like forever!"

    show keitaro thinking2 at right2
    voice audio.keitaro_v_thinking5a
    k "Did you miss me?"

    hide yoichi2_casual
    hide yoichi2 pout1
    show yoichi_casual at left2
    show yoichi playful1 at left2
    voice audio.yoichi_v_sarcastic2
    yi "DUH! Of course I did, you dummy!"

    show yoichi talking2 at left2
    voice audio.yoichi_v_hey1
    yi "But hey, you look good in that school uniform!"

    show keitaro talking1 at right2
    voice audio.keitaro_v_well1
    k "To be honest, it feels weird to not be wearing my scout uniform when I’m here. I’ve gotten so used to it!"

    show keitaro talking1 at right2
    voice audio.keitaro_v_conjunction1b
    k "Anyway! How have you been? Have you been helping Scoutmaster Yoshi around the camp? And how are the puppies?"

    show yoichi laugh1 at left2
    voice audio.yoichi_v_hehe6
    yi "Hehe, slow down, Keitaro! I’ll tell you everything when we get to the mess hall! The puppies and scoutmasters are waiting for you there."

    show keitaro talking2 at right2
    voice audio.keitaro_v_oh3
    k "Oh, yeah!! The puppies!! How are they?!"

    show yoichi confident3 at left2
    voice audio.yoichi_v_hah1
    yi "You’re not gonna believe how big they’ve grown! They can walk now, too!"

    show keitaro amazed1 at right2
    voice audio.keitaro_v_amazed1
    k "Wow! I’m so excited to see them!!"

    scene cg black with fade
    k "{i}I was so happy that I was able to visit Yoichi… He missed me so much! {/i}"
    k "{i}We spent the whole day together… it was so much fun!{/i}"
    k "{i}I even got the chance to take a few new pictures while I was there! I couldn’t wait to add them to my journal!{/i}"

    k "{i}The puppies have gotten so big! Yoichi and the scoutmasters have really taken good care of them!{/i}"
    k "{i}They looked so adorable jumping around and enjoying their new family!{/i}"
    k "{i}Little Keichi kept clinging onto me, licking me the whole time I was at camp!{/i}"
    k "{i}I couldn't be prouder of Yoichi for raising our puppies so well.{/i}"

    k "{i}Of course, I spent some quality time with Yoichi too! We finally got the chance to take a bath together!! {/i}"
    k "{i}We talked about so many things, catching up about my school life and his stay at Camp Buddy while we were away from each other.{/i}"
    k "{i}Obviously, we missed each other a lot. The whole day didn’t feel like it could fit all the fun we had.{/i}"

    scene cg black with fade
    k "{i}Yoichi’s smile was so nice to see… It seemed that even though it took him some time, he finally moved on from his past and is looking towards the future!{/i}"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ time_transition_day_to_sunset()

    scene bg_entrance_day with fade
    $ location = location_entrance
    show screen location
    show screen timeline
    show screen quick_menu
    play music fireside loop
    play bgsound birds loop

    show keitaro_school at left2
    show keitaro sad2 at left2
    show yoichi2_casual at right2
    show yoichi2 annoyed1 at right2
    voice audio.keitaro_v_sad2
    k "Aww… I can’t believe I have to leave already… The day went by so fast!"

    voice audio.yoichi_v_agree9b
    yi "Yeah, it did. But it had to end at some point, I guess."

    show yoichi2 thinking1 at right2
    voice audio.yoichi_v_thinking1
    yi "When are you gonna come back?"

    show keitaro worry1 at left2
    voice audio.keitaro_v_well2
    k "W-Well, I’m not too sure, since it’ll depend on school… But I promise to try and be back at least once a month!"

    show yoichi2 annoyed1 at right2
    voice audio.yoichi_v_annoyed5b1
    yi "Ugh… That’s gonna be so long…"

    show yoichi2 sigh1 at right2
    voice audio.yoichi_v_sigh2
    yi "But I get it – school can really suck sometimes."

    hide yoichi2_casual
    hide yoichi2 sigh1
    show yoichi_casual at right2
    show yoichi talking2 at right2
    voice audio.yoichi_v_hah1
    yi "And anyway, at least I have something to look forward to every month!"

    show keitaro_school at center
    show keitaro worry1 at center
    show yoichi_casual at right
    show yoichi talking2 at right
    with move

    show yoshinori_casual at left
    show yoshinori talking1 at left
    with dissolve

    voice audio.yoshinori_v_keitaro5
    yo "Is everything ready, Keitaro?"

    show keitaro surprised1 at center
    voice audio.keitaro_v_aah2
    k "A-Ah! Yeah, Scoutmaster Yoshi! Thank you again for giving me a ride home!"

    show yoshinori talking2 at left
    voice audio.yoshinori_v_response2
    yo "No problem, Keitaro! It’s my pleasure!"

    show keitaro talking1 at center
    voice audio.keitaro_v_agree5a
    k "Okay, Yoichi! I’ll be going home now!"
    k "Don’t miss me too much, alright?"

    hide yoichi_casual
    hide yoichi talking2
    show yoichi2_casual at right
    show yoichi2 talking2 at right
    voice audio.yoichi_v_agree2
    yi "Yeah, yeah. I’ll see you next month like you promised!"

    show keitaro_school at right
    show keitaro playful1 at right
    with move

    show keitaro_school at center
    show keitaro playful1 at center
    with move

    k "*kisses Yoichi on the cheek*"

    show keitaro compassion3 at center
    voice audio.keitaro_v_iloveyou1b
    k "I love you, Yoichi~"

    show yoichi2 smile1 at right
    voice audio.yoichi_v_iloveyou2a2
    yi "I love you too..."

    hide yoichi2_casual
    hide yoichi2 smile1
    show yoichi_casual at right
    show yoichi rage2 at right
    voice audio.yoichi_v_argh2
    yi "J-Just go already! You’re embarrassing both of us!" with vpunch

    show keitaro laugh2 at center
    voice audio.keitaro_v_laugh1
    k "Haha, alright! Bye, Yoichi!"

    show yoichi talking2 at right
    voice audio.yoichi_v_goodbye1
    yi "Seeya…"

    scene cg black with fade
    k "{i}Even though summer vacation was over, I felt like it never really ended – I spent so much time at Camp Buddy with Yoichi! {/i}"
    k "{i}At the end of every month, Yoichi would be waiting for me at the entrance like an excited puppy.{/i}"
    k "{i}And sometimes we managed to have some of our friends to come over too! We were having the time of our lives! {/i}"
    k "{i}Of course, time flies when you’re having fun. Before we knew it, it was summer vacation again! {/i}"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg white with Dissolve(5.0)

    scene bg_entrance_day with fade
    $ location = location_entrance
    $ day = timeline_day01
    $ day_num = "Day 01"
    show screen location
    show screen timeline
    show screen quick_menu
    play music camping_time loop
    play bgsound birds loop

    show yoichi2_camp at center
    show yoichi2 normal1 at center
    yi "..."

    show yoichi2_camp at left2
    show yoichi2 normal1 at left2
    with move

    show yuki_keichi at right2
    with dissolve

    voice audio.yuki_v_bark2
    ke "*bark* *bark*"

    hide yoichi2_camp
    hide yoichi2 normal1
    show yoichi_camp at left2
    show yoichi talking1 at left2
    voice audio.yoichi_v_thinking4b
    yi "Hey there, Keichi~! Where are your brothers?"

    show yoichi_camp at p5_1
    show yoichi normal1 at p5_1
    show yuki_keichi at p5_2
    with move

    show yuki_torchhead at p5_3
    show yuki_twinkerbell at p5_4
    show yuki_mrperfect at p5_5
    with dissolve

    voice audio.yuki_v_bark2
    th "*bark* *bark* *bark*"

    show yoichi angry1 at p5_1
    voice audio.yoichi_v_hey1
    yi "Shush, Torch-head! You’re starting to sound like your uncle."

    voice audio.yuki_v_whimper1
    tw "*whimper*"

    show yoichi angry3 at p5_1
    voice audio.yoichi_v_agree2
    yi "Yeah, yeah, Twinkerbell… I know you can’t wait to see Keitaro too~"
    yi "You three better behave like Mr. Perfect here, got that? We have to impress Keitaro~!"

    voice audio.yuki_v_bark1
    mp "*bark*"

    show yoichi excited1 at p5_1
    voice audio.yoichi_v_hehe6
    yi "Any minute now…"

    voice audio.keitaro_v_yoichi7
    k "YOICHI!!!"

    show yoichi talking1 at p5_1
    voice audio.yoichi_v_hey1
    yi "Hey! We’re over here, Keitaro!"

    show yuki_keichi at p7_4c
    show yuki_torchhead at p7_5c
    show yuki_twinkerbell at p7_6c
    show yuki_mrperfect at p7_7c
    show yoichi_camp at p7_3c
    show yoichi talking1 at p7_3c
    with move

    show keitaro_camp at p7_1c
    show keitaro relief1 at p7_1c
    show keitaro_collar1 at p7_1c
    with dissolve

    voice audio.keitaro_v_relief2
    k "Whew…! Sorry I’m late!"

    show yuki_keichi at p7_2c
    show yuki_torchhead at p7_3c
    show yuki_twinkerbell at p7_4c
    show yuki_mrperfect at p7_5c
    show yoichi_camp at p7_6c
    show yoichi talking1 at p7_6c
    with move

    voice audio.yuki_v_bark2
    dog "*bark* *bark*"

    show keitaro panic2 at p7_1c
    voice audio.keitaro_v_panic3
    k "Wah! Easy there, boys~! You’re not little pups anymore~!"

    hide yoichi_camp
    hide yoichi talking1
    show yoichi2_camp at p7_6c
    show yoichi2 playful1 at p7_6c
    voice audio.yoichi_v_hehe6
    yi "Hehe! It’s only been two weeks, but it looks like they really missed you!"

    show keitaro compassion3 at p7_1c
    voice audio.keitaro_v_aww1
    k "Aww~ I missed you all too~! You’ve all grown so big and healthy! Your dad is really taking care of you guys, huh?"

    show yoichi2 annoyed1 at p7_6c
    voice audio.yoichi_v_nyeh1a2
    yi "Meh~ They barely even need me now. They’ve grown so independent. Just like me~"

    show yoichi2 thinking1 at p7_6c
    voice audio.yoichi_v_thinking2
    yi "I can’t help but notice, is that Yuki’s collar you’re wearing?"

    show keitaro talking1 at p7_1c
    voice audio.keitaro_v_agree2
    k "Yeah! It’s fits just right! Do you like it?"

    hide yoichi2_camp
    hide yoichi2 thinking1
    show yoichi_camp at p7_6c
    show yoichi laugh3 at p7_6c
    voice audio.yoichi_v_happy1
    yi "Hahaha! You look ridiculous!"

    hide keitaro_camp
    hide keitaro talking1
    hide keitaro_collar1
    show keitaro2_camp at p7_1c
    show keitaro2 sad2 at p7_1c
    show keitaro_collar2 at p7_1c
    voice audio.keitaro_v_sad3
    k "Aww… I was so sure you’d think it would look cool on me…"

    show yoichi playful3 at p7_6c
    voice audio.yoichi_v_hehe1
    yi "Just kidding, Keitaro~ It looks good on you, really."
    yi "Anyway, why don’t you boys go inside now? Keitaro will feed the one who behaves the best first!"

    voice audio.yuki_v_bark1
    dog "*bark*"

    hide yuki_keichi
    hide yuki_torchhead
    hide yuki_twinkerbell
    hide yuki_mrperfect
    with dissolve

    show keitaro2_camp at left2
    show keitaro2 normal1 at left2
    show keitaro_collar2 at left2
    show yoichi_camp at right2
    show yoichi normal1 at right2
    with move

    hide keitaro2_camp
    hide keitaro2 normal1
    hide keitaro_collar2
    show keitaro_camp at left2
    show keitaro smile2 at left2
    show keitaro_collar1 at left2
    voice audio.keitaro_v_laugh4
    k "Ahh… It’s good to be back here again, and for the whole summer this time!"

    show yoichi talking2 at right2
    voice audio.yoichi_v_agree9a1
    yi "Yeah! It’ll be great having you around for more than just a few days now!"

    show keitaro laugh2 at left2
    voice audio.keitaro_v_laugh1
    k "Haha, yeah! "

    show keitaro_camp at p6_5
    show keitaro laugh1 at p6_5
    show keitaro_collar1 at p6_5
    show yoichi_camp at p6_6
    show yoichi talking2 at p6_6
    with move

    show connor_casual at p6_1
    show jirou_casual at p6_2
    with dissolve

    ji "Whoa…. This place looks a lot bigger than I thought…!"
    co "I know right?! I can’t wait to go inside!"
    ji "Hey! Looks like some of the campers are over there! Let’s go inside with them!"

    show connor_casual at p4_1
    show jirou_casual at p4_2
    show keitaro_camp at p4_3
    show keitaro surprised1 at p4_3
    show keitaro_collar1 at p4_3
    show yoichi_camp at p4_4
    show yoichi normal1 at p4_4
    with move

    ji "Hey there! You two are scouts at Camp Buddy, right?"

    show keitaro talking1 at p4_3
    voice audio.keitaro_v_greeting2
    k "Oh, hello there! Yes, we are! You two must be new recruits?"

    co "Yup! My name is Connor, and this is my buddy, Jirou!"

    hide yoichi_camp
    hide yoichi normal1
    show yoichi2_camp at p4_4
    show yoichi2 thinking1 at p4_4
    voice audio.yoichi_v_thinking2
    yi "Hmm… You two smell familiar…."

    co "Hold on, Jirou! I think we’ve met these guys before! "
    co "Aren’t you two the ones who sold us cookies and gave us brochures last year?!"

    show keitaro talking2 at p4_3
    voice audio.keitaro_v_oh3
    k "Oh yeah…! I think I remember you guys too!"
    k "You guys really enrolled at Camp Buddy! We’re so glad to meet you again!"

    co "Yeah! I hope we get to know more about each other this summer~!"
    ji "Are you sure, Connor? That purple-haired guy looks like trouble…"

    hide yoichi2_camp
    hide yoichi2 thinking1
    show yoichi_camp at p4_4
    show yoichi angry1 at p4_4
    voice audio.yoichi_v_hey2
    yi "Hey! I can hear you over here, you ragdoll!"

    co "A-Ah…! I’m sorry about my friend! He can be a little careless with his words sometimes!"

    show yoichi playful1 at p4_4

    yi "Now that I think about it, I do remember you two, especially this Hiro rip-off! He was the one who tried to grab a cookie box for free!"

    co "Yup, that’s us!"

    ji "Hey, Connor! We really need to hurry! I’ve heard there are already hundreds of new campers inside! We can’t miss a thing!"

    show jirou_casual at p6_6
    with move

    hide jirou_casual with moveoutright

    show connor_casual at p6_6
    with move

    co "H-Hey, Jirou…! Wait for me..! "

    hide connor_casual with moveoutright

    show keitaro_camp at left2
    show keitaro amazed2 at left2
    show keitaro_collar1 at left2
    show yoichi_camp at right2
    show yoichi grin1 at right2
    with move

    voice audio.keitaro_v_amazed1
    k "Whoa… Are there really that many people inside?"

    show yoichi talking4 at right2

    yi "Yeah, it kinda freaked me out – it’s crazy seeing them all after spending a year with the place so empty."
    yi "And there are some new scoutmasters too!"

    hide yoichi_camp
    hide yoichi talking4
    show yoichi2_camp at right2
    show yoichi2 sigh1 at right2
    voice audio.yoichi_v_sigh1
    yi "It makes me miss the old, run-down Camp Buddy - when it was just the few of us."

    show keitaro grin1 at left2
    voice audio.keitaro_v_dontworry2
    k "Don’t worry, Yoichi. New things like this are what make our lives here at camp fun and exciting!"
    k "Besides, isn’t this what we all worked hard for last year? "

    show yoichi2 talking1 at right2

    yi "Yeah, and it paid off big time…"
    yi "Anyway~! The real Torch-head, Twinkerbell and Mr. Perfect are already inside~!"

    show keitaro panic1 at left2
    voice audio.keitaro_v_panic3
    k "W-Wah…! Really?! Why didn’t you tell me sooner?"

    show yoichi2 playful1 at right2
    voice audio.yoichi_v_conjunction1e
    yi "Well, you didn’t ask~"
    yi "And it’s not just them too, so we better not keep them waiting~"

    show keitaro talking1 at left2
    voice audio.keitaro_v_rush2
    k "Right! Let’s go!"

    hide keitaro talking1
    hide keitaro_collar1
    hide yoichi2 playful1
    hide yoichi2_camp
    hide keitaro_camp
    hide screen location
    hide screen timeline
    hide screen quick_menu


    show cg yoichi10 with dissolve

    voice audio.keitaro_vs27_line1
    k "It’s time for a new adventure in Camp Buddy!!!"

    window hide

    show cg yoichi10:
        yalign 1.0 xalign 0.5
        linear 10 yalign 0.0

    $ renpy.music.stop(channel='music', fadeout = 9.0)
    $ renpy.pause(9, hard=True)
    scene cg white with dissolve
    $ renpy.pause(5, hard=True)

    $ persistent.routes_completed.append("yoichi")
    $ renpy.save_persistent()

    scene cg black with fade
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
