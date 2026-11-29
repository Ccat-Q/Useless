label day17_natsumi:
    $ day = timeline_day17
    $ day_num = "Day 17"
    $ time = timeline_timeday
    scene bg_tent_day with fade
    show screen location
    show screen timeline
    show screen quick_menu
    play music outdoors loop

    show keitaro2_sleep at center
    show keitaro2 tired2 at center
    voice audio.keitaro_v_yawn1a
    k "*yawn* "

    show keitaro2 thinking1 at center
    voice audio.keitaro_v_thinking5a
    k "Hmm… Looks like everyone’s still asleep… except…"

    show keitaro2 worry2 at center
    voice audio.keitaro_v_natsumi2
    k "…Natsumi. Where is he?"

    play sound whistleweak
    hide keitaro2_sleep
    hide keitaro2 worry2
    show keitaro_sleep at center
    show keitaro confused1 at center
    voice audio.keitaro_v_surprised6
    k "Eh? What’s going on outside…? "

    hide keitaro_sleep
    hide keitaro confused1
    show keitaro2_sleep at center
    show keitaro2 thinking1 at center
    voice audio.keitaro_v_unsure3
    k "Maybe Natsumi's already up and helping outside."
    k "I should go and check up on him."

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.pause (1.0, hard=True)

    scene bg_beach_day_tent with fade
    $ location = location_beach
    show screen location
    show screen timeline
    show screen quick_menu
    play music beachside_day loop
    play bgsound sfxloop_wavesday loop

    show natsumi_sleep at left2
    show natsumi normal1 at left2
    show keitaro_sleep at right2
    show keitaro talking2 at right2
    voice audio.keitaro_v_natsumi1
    k "Hey there, Natsumi! You’re up early today!"

    show natsumi talking1 at left2
    voice audio.natsumi_v_greeting3a
    n "Oh, good morning, Keitaro! Haha, I guess I'm not the only one."

    show keitaro thinking2 at right2
    voice audio.keitaro_v_thinking2
    k "I woke up, but I didn't see you in the tent. Then I heard the whistle, so I thought you might've already gotten busy out here. "

    show natsumi talking1 at left2
    voice audio.natsumi_v_conjunction2
    n "I am, actually! I was just helping Scoutmaster Yoshi gather some firewood for tonight’s campfire!"

    show keitaro talking2 at right2
    voice audio.keitaro_v_oh3
    k "O-Oh…! You’re doing chores this early?"

    show natsumi talking2 at left2
    voice audio.natsumi_v_unsure1
    n "Well, I wouldn’t say they’re chores, really. I’m simply just doing my normal duties!"
    n "You did have to wake me up when I slept in yesterday. And I noticed I haven’t been actively helping around like I used to."

    show natsumi thinking1 at left2
    voice audio.natsumi_v_thinking3a
    n "I know we’re on a vacation here, but that shouldn’t change the fact that the scoutmasters can count on me whenever they need!"

    show keitaro normal2 at right2
    voice audio.keitaro_v_agree5a
    k "Oh, alright, Natsumi…"

    hide natsumi_sleep
    hide natsumi thinking1
    show natsumi2_sleep at left2
    show natsumi2 compassion2 at left2
    voice audio.natsumi_v_conjunction8b
    n "I know you’re worried that I might be overworking again, Keitaro, but I promise I’m not."
    n "I’m just finding the right balance between relaxing and doing my responsibilities!"

    show natsumi2_sleep at center
    show natsumi2 normal1 at center
    show keitaro_sleep at right
    show keitaro normal1 at right
    with move

    show yoshinori_camp at left
    show yoshinori talking2 at left
    with dissolve

    voice audio.yoshinori_v_natsumi1
    yo "Natsumi! Please wake the scouts up and tell them to get changed. Our activity's all prepared, and we can start immediately!"

    show yoshinori talking1 at left
    voice audio.yoshinori_v_goodmorning1a
    yo "Oh, and good morning, Keitaro! You're quite the early bird this morning too! "
    yo "I suppose that’s one less scout to wake up now, Natsumi! "

    hide natsumi2_sleep
    hide natsumi2 normal1
    show natsumi_sleep at center
    show natsumi laugh1 at center
    voice audio.natsumi_v_laugh1
    n "Haha, yes, sir! I’ll gather everyone right away!"

    show yoshinori talking1 at left
    voice audio.yoshinori_v_agree6a
    yo "Good! That’s the Natsumi I know! "

    hide yoshinori_camp
    hide yoshinori talking1
    with dissolve

    show natsumi_sleep at left2
    show natsumi normal1 at left2
    show keitaro_sleep at right2
    show keitaro talking1 at right2
    with move

    voice audio.keitaro_v_rush2
    k "Let me help you wake the others up, Natsumi!"

    show natsumi talking1 at left2
    voice audio.natsumi_v_gratitude2
    n "Thanks, Keitaro!"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    play sound clotheschanging
    $ renpy.pause (2.0, hard=True)

    scene bg_beach_day_tent with fade
    $ location = location_beach
    show screen location
    show screen timeline
    show screen quick_menu
    play music coastal_groove loop
    play bgsound sfxloop_wavesday loop

    show hunter_swim at p5_1
    show hunter surprised1 at p5_1
    show natsumi_swim2 at p5_2
    show natsumi normal1 at p5_2
    show keitaro_swim at p5_3
    show keitaro normal1 at p5_3
    show hiro_swim at p5_4
    show hiro normal1 at p5_4
    show yoichi2_swim at p5_5
    show yoichi2 normal1 at p5_5
    voice audio.hunter_v_surprised2
    hu "Looks like everyone’s here already."

    show natsumi laugh1 at p5_2
    voice audio.natsumi_v_isntitgreat1
    n "It’s a good thing we all assembled early, huh?"

    hide hiro_swim
    hide hiro normal1
    show hiro2_swim at p5_4
    show hiro2 confused1 at p5_4
    voice audio.hiro_v_thinking1
    hi "Umm… I thought this trip was a full vacation. How come we're having another activity again?"

    show yoichi2 talking3 at p5_5
    voice audio.yoichi_v_agree7a
    yi "Yeah! The hell do these scoutmasters want now? I'm so done with all these lame activities, ugh. "

    show keitaro surprised1 at p5_3
    voice audio.keitaro_v_oh3
    k "Oh! It looks like we're about to find out, Yoichi. Here they come now."

    hide hunter_swim
    hide hunter surprised1
    hide natsumi_swim2
    hide natsumi laugh1
    hide keitaro_swim
    hide keitaro surprised1
    hide hiro2_swim
    hide hiro2 confused1
    hide yoichi2_swim
    hide yoichi2 talking3
    with dissolve

    show goro_swim at p4_1
    show goro normal1 at p4_1
    show yuri_swim at p4_2
    show yuri normal1 at p4_2
    show yoshinori_swim at p4_3
    show yoshinori normal1 at p4_3
    show aiden2_swim at p4_4
    show aiden2 normal1 at p4_4
    with dissolve

    voice audio.yoshinori_v_assemble1
    yo "Alright! Looks like everyone’s here!"

    hide yoshinori_swim
    hide yoshinori normal1
    show yoshinori2_swim at p4_3
    show yoshinori2 talking1 at p4_3
    voice audio.yoshinori_v_request2
    yo "I have an announcement for all of you!"

    show yoshinori2 talking3 at p4_3
    voice audio.Yoshinori_v_conjunction1b
    yo "As I was saying! I’ve gathered you all this morning for a surprise activity!"
    yo "I know we told you guys that this trip was supposed to be a vacation but I guarantee that this activity is fun and filled with excitement!"

    show yoshinori2 talking1 at p4_3
    voice audio.yoshinori_v_scout1d1
    yo "We’re going to have a badge-earning activity!"
    yo "I have here a list of possible badges you can earn! Each of the badges corresponds to certain tasks or good deeds you have to do in order for you to earn them!"

    show aiden2 talking1 at p4_4
    voice audio.aiden_v_excited2
    a "Yoshi has been working on these extra special badges just for you guys!"

    show yoshinori2 grin1 at p4_3
    voice audio.yoshinori_v_right1
    yo "Ah, yes! These badges are carefully hand-crafted, definitely one of a kind!"
    yo "You campers don’t have to worry about the category of the tasks since I’ve made sure we’ve got a badge for each of your varying interests!"

    show yoshinori2 talking1 at p4_3
    voice audio.yoshinori_v_conjunction4a
    yo "There’s no failing in this activity! I just want you all to discover yourselves better and be rewarded for the effort you exert!"
    yo "What’s amazing is you get to keep the badges that you earn even after your program here in Camp Buddy!"

    hide goro_swim
    hide goro normal1
    hide yuri_swim
    hide yuri normal1
    hide yoshinori2_swim
    hide yoshinori2 talking1
    hide aiden2_swim
    hide aiden2 talking1
    with dissolve

    show keitaro_swim at p5_1
    show keitaro normal1 at p5_1
    show hiro_swim at p5_2
    show hiro normal1 at p5_2
    show hunter_swim at p5_3
    show hunter normal1 at p5_3
    show yoichi_swim at p5_4
    show yoichi angry6 at p5_4
    show natsumi_swim2 at p5_5
    show natsumi amazed1 at p5_5
    with dissolve

    voice audio.yoichi_v_lame3
    yi "LAME! I knew these geezers completely misunderstood the concept of fun!"

    voice audio.natsumi_v_excited1
    n "This is actually exciting, Yoichi! We get to earn limited-edition badges! It’s perfect for my collection!"

    show keitaro excited1 at p5_1
    voice audio.keitaro_v_amazed1
    k "Oh wow..! Now that you mentioned it, we haven’t had a badge-earning activity since we got here!"

    show natsumi grin3 at p5_5
    voice audio.natsumi_v_laugh1
    n "You don’t have to wait for an activity to earn a badge, Keitaro! You can earn one even during regular days!"
    n "You just have to show the scoutmasters your talents and they will reward you with a badge!"

    hide keitaro_swim
    hide keitaro excited1
    hide hiro_swim
    hide hiro normal1
    hide hunter_swim
    hide hunter normal1
    hide yoichi_swim
    hide yoichi angry6
    hide natsumi_swim2
    hide natsumi grin3
    with dissolve

    show yuri_swim at p4_1
    show yuri normal1 at p4_1
    show goro2_swim at p4_2
    show goro2 talking2 at p4_2
    show yoshinori_swim at p4_3
    show yoshinori surprised2 at p4_3
    show aiden2_swim at p4_4
    show aiden2 normal1 at p4_4
    with dissolve

    voice audio.goro_v_assemble1b
    g "I want to make a small announcement too before we proceed with the activity!"
    g "Scoutmaster Yoshinori is doing his best to give all of you the greatest possible experience from this summer camp program! "

    show goro2 angry2 at p4_2
    voice audio.goro_v_request4
    g "Don’t you dare let him down and give it your best shot!"
    g "Keep in mind that I will be observing this activity with my full attention!"

    voice audio.yoshinori_v_goro3
    yo "Sir...!"

    show aiden2 surprised4 at p4_4
    voice audio.aiden_v_impressed2
    a "Wow, Gramps! That was probably the nicest thing you’ve ever said to Yoshi."

    hide goro2_swim
    hide goro2 angry2
    show goro_swim at p4_2
    show goro angry9 at p4_2
    voice audio.goro_v_annoyed2b
    g "I told you. Stop calling me Gramps!"
    g "Don’t you have something to do?!"

    show aiden2 surprised3 at p4_4
    voice audio.aiden_v_agree1a
    a "Oh yeah!"

    hide aiden2_swim
    hide aiden2 surprised3
    show aiden_swim at p4_4
    show aiden grin2 at p4_4
    voice audio.aiden_v_conjunction1a
    a "Alright, everyone! For those who are interested in earning badges through athletic and physical activities, follow me!"

    hide aiden_swim
    hide aiden grin2
    with dissolve

    show yuri talking3 at p4_1
    voice audio.yuri_v_confident2
    yu "And for those who lean more into creative activities, just follow me!"

    hide yuri_swim
    hide yuri talking3
    with dissolve

    hide yoshinori_swim
    hide yoshinori surprised2
    show yoshinori2_swim at p4_3
    show yoshinori2 talking1 at p4_3
    voice audio.yoshinori_v_campers1a
    yo "Campers! Take your time deciding which of these special badges you want to earn! Your choices have to be based on what individually defines you!"
    yo "Your scoutmasters will be waiting for each of you!"

    show yoshinori2 grin1 at p4_3
    voice audio.yoshinori_v_goodbye3a
    yo "Dismissed!"

    hide yoshinori2_swim
    hide yoshinori2 grin1
    hide goro_swim
    hide goro angry9
    with dissolve

    show keitaro_swim at p5_1
    show keitaro excited1 at p5_1
    show hiro_swim at p5_2
    show hiro normal1 at p5_2
    show hunter_swim at p5_3
    show hunter normal1 at p5_3
    show yoichi_swim at p5_4
    show yoichi normal1 at p5_4
    show natsumi_swim2 at p5_5
    show natsumi normal1 at p5_5
    with dissolve

    voice audio.keitaro_v_excited1
    k "I’m so excited! I can’t wait to earn that special badge!"

    hide hunter_swim
    hide hunter normal1
    show hunter2_swim at p5_3
    show hunter2 confused2 at p5_3
    voice audio.hunter_v_thinking4
    hu "How exactly is this activity going to work..?"

    show natsumi thinking2 at p5_5
    voice audio.natsumi_v_thinking1
    n "As a summary: A scout will have a simple task to fulfill for the corresponding badge he wants to earn!"

    show natsumi talking1 at p5_5
    n "For example, I earned my cleanliness badge back at the camp, when I assisted Sir Aiden in cleaning the campgrounds and doing the laundry!"
    n "I believe the method will almost be the same to earn these special badges! "

    hide hiro_swim
    hide hiro normal1
    show hiro2_swim at p5_2
    show hiro2 confused2 at p5_2
    voice audio.hiro_v_confused1
    hi "That's cool and all, but do you guys really think Scoutmaster Yoshi prepared every kind of badge we could think of? "

    show keitaro talking2 at p5_1
    voice audio.keitaro_v_agree2
    k "Yeah. That sounded like a lot of work for him if he did make so many badges in advance."

    show natsumi surprised2 at p5_5
    voice audio.natsumi_v_surprised1
    n "Oh don’t worry! I’m pretty sure Scoutmaster Yoshinori didn’t mind crafting all the possible hobbies and interests all of us can think of!"

    show natsumi smile2 at p5_5
    n "And if not, he’ll gladly make one just for you!"
    hide yoichi_swim
    hide yoichi normal1
    show yoichi2_swim at p5_4
    show yoichi2 confused2 at p5_4
    voice audio.yoichi_v_doubt4a
    yi "Even the ‘I-don’t-give-a-damn’ badge?"

    show hiro2 pout1 at p5_2
    voice audio.hiro_v_yoichi1
    hi "Now you’re being the killjoy, Wolfboy."

    hide natsumi_swim2
    hide natsumi smile2
    show natsumi2_swim2 at p5_5
    show natsumi2 talking1 at p5_5
    voice audio.natsumi_v_conjunction1
    n "Anyway! You guys should pick an activity that you really enjoy so you can have a lot of fun in the process!"

    voice audio.yoichi_v_thinking2
    yi "So basically, do whatever you want and show it to the scoutmasters?"

    show natsumi2 thinking2 at p5_5
    voice audio.natsumi_v_agree3a
    n "To put it bluntly, yes."

    show yoichi2 tired3 at p5_4
    voice audio.yoichi_v_bored1a
    yi "Booooriiinggg!"

    show yoichi2 talking1 at p5_4
    voice audio.yoichi_v_goodbye2
    yi "Count me out! I’ll just go find something exciting to do!"

    hide yoichi2_swim
    hide yoichi2 talking1
    with dissolve

    show keitaro_swim at p4_1
    show keitaro normal1 at p4_1
    show hiro2_swim at p4_2
    show hiro2 angry3 at p4_2
    show hunter2_swim at p4_3
    show hunter2 normal1 at p4_3
    show natsumi2_swim2 at p4_4
    show natsumi2 normal1 at p4_4
    with move

    voice audio.hiro_v_ugh2
    hi "Ugh. There he goes, being a killjoy again!"

    hide natsumi2_swim2
    hide natsumi2 normal1
    show natsumi_swim2 at p4_4
    show natsumi laugh1 at p4_4
    voice audio.natsumi_v_laugh1
    n "Haha, Yoichi acts like that but I know he’s thinking hard of what badge he wants to earn as well."

    hide hunter2_swim
    hide hunter2 normal1
    show hunter_swim at p4_3
    show hunter talking1 at p4_3
    voice audio.hunter_v_surprised1
    hu "Oh, I think I already know what badge I want to earn… I might actually do alright in this activity! "

    hide hiro2_swim
    hide hiro2 angry3
    show hiro_swim at p4_2
    show hiro talking2 at p4_2
    voice audio.hiro_v_ignored4
    hi "Yeah, me too! I'm totally gonna ace my badge activity! "

    show natsumi laugh2 at p4_4
    voice audio.natsumi_v_impressed2
    n "Wow, I’m actually really curious which ones you guys are going for!"

    show keitaro talking1 at p4_1
    voice audio.keitaro_v_oh3
    k "Oh! We should just try and surprise each other with the badges once we’re done with our activities! "

    show hiro excited1 at p4_2
    voice audio.hiro_v_excited3
    hi "That sounds fun! We should totally do that!"

    show hunter smile1 at p4_3
    voice audio.hunter_v_agree4b2
    hu "I agree!"

    hide hunter_swim
    hide hunter smile1
    show hunter2_swim at p4_3
    show hunter2 thinking1 at p4_3
    voice audio.hunter_v_conjunction1d1
    hu "Although… I guess I should get started on my activity now if I wanna keep up with everyone then. "

    hide hunter2_swim
    hide hunter2 thinking1
    show hunter_swim at p4_3
    show hunter talking1 at p4_3
    voice audio.hunter_v_goodbye2
    hu "I’ll see you guys around! Bye!"

    show hiro talking2 at p4_2
    voice audio.hiro_v_surprised1a
    hi "Oh! I'm gonna go too! I can't wait to show you guys my badge later!"

    hide hiro_swim
    hide hiro talking2
    hide hunter_swim
    hide hunter talking1
    with dissolve

    show keitaro_swim at left2
    show keitaro normal1 at left2
    show natsumi_swim2 at right2
    show natsumi normal1 at right2
    with move

    hide natsumi_swim2
    hide natsumi normal1
    show natsumi2_swim2 at right2
    show natsumi2 thinking1 at right2
    voice audio.natsumi_v_thinking3a
    n "Hmm…"

    show keitaro confused1 at left2
    voice audio.keitaro_v_natsumi10
    k "Oh, what’s up, Natsumi? Still thinking of which badge you wanna go for? "

    show natsumi2 talking1 at right2
    voice audio.natsumi_v_agree3a
    n "Ah, yes, Keitaro. I'm trying to decide how to do this, since I actually have most of the badges already..."

    show natsumi2 talking2 at right2
    voice audio.natsumi_v_but4
    n "But I can’t really get the ones I still need here at the beach, right now. So, I'm not sure how this activity will go..."
    n "Although, you’re probably going for the photography badge, Keitaro. Am I right? "

    show keitaro panic2 at left2
    voice audio.keitaro_v_aah2
    k "Ack! There goes my surprise… "

    hide natsumi2_swim2
    hide natsumi2 talking2
    show natsumi_swim2 at right2
    show natsumi laugh1 at right2
    voice audio.natsumi_v_laugh2
    n "Haha! Well, it was a little obvious. You do love to take pictures after all~"

    show keitaro talking1 at left2
    voice audio.keitaro_v_agree2
    k "Yeah, I really do~ Haha!"

    hide keitaro_swim
    hide keitaro talking1
    show keitaro2_swim at left2
    show keitaro2 thinking1 at left2
    voice audio.keitaro_v_thinking5a
    k "Speaking of, do you already have the photography badge, Natsumi?"

    show natsumi talking2 at right2
    voice audio.natsumi_v_conjunction2a
    n "Not yet, Keitaro. I was going to try and earn it this term, but one scout accidentally broke the only camera the scoutmasters used to lend for the activity."

    hide keitaro2_swim
    hide keitaro2 thinking1
    show keitaro_swim at left2
    show keitaro surprised1 at left2
    voice audio.keitaro_v_oh3
    k "Oh! How about we earn it together with my camera then, Natsumi?"

    show natsumi amazed1 at right2
    voice audio.natsumi_v_happy2a
    n "That does sound fun, Keitaro! I’m sure the photography badge will be a great addition to my collection!"

    show keitaro amazed2 at left2
    voice audio.keitaro_v_amazed2
    k "Great! Where should we start then? "

    show natsumi surprised1 at right2
    voice audio.natsumi_v_surprised1
    n "Oh! Let’s check my badge collection pocket manual! "

    hide keitaro_swim
    hide keitaro amazed2
    show keitaro2_swim at left2
    show keitaro2 confused3 at left2
    voice audio.keitaro_v_surprised7
    k "Eh? Where did you get that?"

    show natsumi smile1 at right2
    voice audio.natsumi_v_unsure1
    n "I always make sure I have it in my bag! And when Scoutmaster Yoshi mentioned we’d have an activity earlier, I brought it out here with me!"

    show keitaro2 thinking1 at left2
    voice audio.keitaro_v_thinking1
    k "Umm… Okay…?"

    show natsumi talking1 at right2
    voice audio.natsumi_v_agree6a
    n "Okay~ According to this rulebook, 'The photography badge can be earned by capturing a photographic subject that’s relevant to both the values of the camp and individuality of the scout.'"
    n "'The photo needs to have a proper amount of light and an angle that captures the subject of the photo with appropriate focus and composition.'"

    hide natsumi_swim2
    hide natsumi talking1
    show natsumi2_swim2 at right2
    show natsumi2 thinking3 at right2
    voice audio.natsumi_v_thinking3c
    n "'For beginners, you may follow the recommended tips and guidelines to enhance the aesthetic impact of the photograph as stated below…'"
    n "'Guideline No. 1: The Rule of Thirds. The most basic of all photography rules requires using a grid of nine equal sections on the photo to position the subject or subjects on the points of intersection…'"

    show keitaro2 thinking2 at left2
    voice audio.keitaro_v_thinking1
    k "Umm… That actually makes sense, but-"

    show natsumi2 laugh1 at right2
    voice audio.natsumi_v_laugh1
    n "Haha, I know it probably sounds too technical, but maybe some other guidelines here will be easier to apply…! "

    show natsumi2 thinking1 at right2
    voice audio.natsumi_v_conjunction1
    n "'Guideline No. 3: Symmetry and Patterns. Filling the frame that has elements of symmetry or repeating patterns exudes more impact to the point of interest-'"

    show keitaro2 talking2 at left2
    voice audio.keitaro_v_natsumi3
    k "W-Wait, Natsumi…! You might be taking the guidelines in that book too literally."
    k "We can also try to have fun and do what feels most natural when we take the photo… That’s what I do when I take pictures."

    hide natsumi2_swim2
    hide natsumi2 thinking1
    show natsumi_swim2 at right2
    show natsumi talking1 at right2
    voice audio.natsumi_v_agree3a
    n "Ah, right! I just thought we'd try and follow the guidelines for our best shot at getting the badge, Keitaro."

    show keitaro2 talking1 at left2
    voice audio.keitaro_v_well1
    k "Well, I think we should focus on the subject of the photo itself. It should be something that represents you the best, like- "

    $ shuffle_menu()
    $ working = False
    menu:
        k "Well, I think we should focus on the subject of the photo itself. It should be something that represents you the best, like-{fast}"
        "Doing chores!":
            $ working = True
            $ score_natsumi -= 1
            hide keitaro2_swim
            hide keitaro2 talking1
            show keitaro_swim at left2
            show keitaro excited1 at left2
            voice audio.keitaro_v_idea1
            k "…Doing chores!"

            hide natsumi_swim2
            hide natsumi talking1
            show natsumi2_swim2 at right2
            show natsumi2 confused1 at right2
            voice audio.natsumi_v_confused3a
            n "Huh…?"

            show keitaro panic1 at left2
            voice audio.keitaro_v_aah2
            k "A-Ah, I mean… anything that you’re really interested in!"

            hide natsumi2_swim2
            hide natsumi2 confused1
            show natsumi_swim2 at right2
            show natsumi surprised1 at right2
            voice audio.natsumi_v_surprised1
            n "Oh, you meant like a hobby!"

            show keitaro talking1 at left2
            voice audio.keitaro_v_agree2
            k "Y-Yeah…!"

            show natsumi talking1 at right2
            voice audio.natsumi_v_unsure1
            n "Beetles really are my favorite! I collect a lot of them during the summer to look at them and set them free afterwards."

            show natsumi confused1 at right2
            voice audio.natsumi_v_question1
            n "How about a beetle, Keitaro? I enjoy collecting and looking at them! Maybe that'll work!"

            show keitaro amazed1 at left2
            voice audio.keitaro_v_amazed2
            k "That’s a great idea, Natsumi!"
        "Swimming!":
            $ working = True
            hide keitaro2_swim
            hide keitaro2 talking1
            show keitaro_swim at left2
            show keitaro excited1 at left2
            voice audio.keitaro_v_idea1
            k "…Swimming!"

            hide natsumi_swim2
            hide natsumi talking1
            show natsumi2_swim2 at right2
            show natsumi2 surprised1 at right2
            voice audio.natsumi_v_surprised1
            n "Oh! I get it…! Like a hobby, right?"

            show keitaro talking1 at left2
            voice audio.keitaro_v_agree2
            k "Yeah! It could be anything you’re interested in!"

            hide natsumi2_swim2
            hide natsumi2 confused1
            show natsumi_swim2 at right2
            show natsumi confused1 at right2
            voice audio.natsumi_v_question1
            n "How about a beetle, Keitaro? I enjoy collecting and looking at them! Maybe that'll work!"

            show keitaro amazed1 at left2
            voice audio.keitaro_v_amazed2
            k "That’s a great idea, Natsumi!"

            show natsumi smile1 at right2
            voice audio.natsumi_v_unsure1
            n "Beetles really are my favorite! I collect a lot of them during the summer to look at them and set them free afterwards."
        "Your hobbies!":
            $ working = True
            $ score_natsumi += 1
            hide keitaro2_swim
            hide keitaro2 talking1
            show keitaro_swim at left2
            show keitaro excited1 at left2
            voice audio.keitaro_v_idea1
            k "…Your hobbies! "
            k "You used to collect bugs when you were younger, right?"

            show natsumi amazed1 at right2
            voice audio.natsumi_v_impressed2
            n "Wow, Keitaro! You remembered!"

            show keitaro talking2 at left2
            voice audio.keitaro_v_oh4
            k "Oh, you kinda mentioned it on our first camping trip~!"

            show natsumi compassion1
            voice audio.natsumi_v_aww1
            n "Aww~ I’m really touched!"

            show natsumi talking1 at right2
            voice audio.natsumi_v_unsure1
            n "Beetles really are my favorite! I collect a lot of them during the summer to look at them and set them free afterwards."
        "Your favorite animal!":
            $ working = True
            $ score_natsumi += 2
            hide keitaro2_swim
            hide keitaro2 talking1
            show keitaro_swim at left2
            show keitaro excited1 at left2
            voice audio.keitaro_v_idea1
            k "…Your favorite animal! I remember you told me beetles were your favorite insects!"

            show natsumi amazed1 at right2
            voice audio.natsumi_v_impressed2
            n "Wow, Keitaro! You remembered!"

            show keitaro talking1 at left2
            voice audio.keitaro_v_oh4
            k "Oh, you kinda mentioned it on our first camping trip~!"

            show natsumi compassion1 at right2
            voice audio.natsumi_v_aww1
            n "Aww~ I’m really touched!"

            show keitaro laugh1 at left2
            voice audio.keitaro_v_agree4b
            k "Of course! Haha! You even told me you’d catch one for me too!"

            show natsumi laugh1 at right2
            voice audio.natsumi_v_laugh1
            n "Haha, did I? I really love collecting beetles during the summer to look at them! They're amazing little creatures!"

    show natsumi talking1 at right2
    voice audio.natsumi_v_conjunction2
    n "I do keep the rare and big ones as pets, though! "
    n "It’s a little strange, isn't it?"

    show keitaro talking1 at left2
    voice audio.keitaro_v_disagree3a
    k "No, not at all! It’s actually really cool! "

    show natsumi compassion1 at right2
    voice audio.natsumi_v_aww1
    n "Aww, I’m glad you think so, Keitaro! Now, I’m really excited about this!"

    show keitaro laugh1 at left2
    voice audio.keitaro_v_laugh2
    k "Haha! Guess we've got a subject for our photography badge then!"

    show keitaro confused1 at left2
    voice audio.keitaro_v_but1
    k "But where do we even find a beetle around here?"

    show natsumi talking1 at right2
    voice audio.natsumi_v_dontworry1
    n "Don’t worry about that, Keitaro! I know just the place!"
    n "They usually hang around on leaves and tree trunks, so we can try the nearby woods to look for them!"

    show keitaro talking1 at left2
    voice audio.keitaro_v_agree5a
    k "Alright, Natsumi! Let me just go get my camera! Then we'll head out!"

    show natsumi smile1 at right2
    voice audio.natsumi_v_agree6a
    n "Sure thing, Keitaro!"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.pause (2.0, hard=True)

    scene bg_forestday with fade
    $ location = location_forest
    show screen location
    show screen timeline
    show screen quick_menu
    play music summer_beetle loop

    show natsumi_swim2 at left2
    show natsumi relief4 at left2
    show keitaro_swim at right2
    show keitaro normal1 at right2
    show keitaro_camera1 at right2
    voice audio.natsumi_v_sigh1
    n "Ahh~ The air here feels so much more refreshing than the beach, doesn't it?"

    show keitaro laugh2 at right2
    voice audio.keitaro_v_agree4b
    k "Haha, yeah! "

    show natsumi laugh2 at left2
    voice audio.natsumi_v_laugh2
    n "Wouldn’t it be funny if a random hunter saw us walking around the woods in our swimsuits?"

    show keitaro laugh2 at right2
    voice audio.keitaro_v_agree6b
    k "I know, right? That’d be so awkward!"

    show keitaro laugh2 at right2
    voice audio.keitaro_v_laugh2
    k "Imagine telling him it's because we're out here hunting for beetles, Natsumi! Hahaha!"

    show natsumi talking4 at left2
    voice audio.natsumi_v_surprised1a
    n "Oh, right! I almost forgot we’re here for that!"

    hide keitaro_swim
    hide keitaro laugh2
    hide keitaro_camera1
    show keitaro2_swim at right2
    show keitaro_camera2 at right2
    show keitaro2 confused1 at right2
    voice audio.keitaro_v_conjunction1b
    k "You really think we'll find one as easy as in our first camping trip, Natsumi?"

    show natsumi talking1 at left2
    voice audio.natsumi_v_unsure1d
    n "In a place as humid and with so much vegetation like this one, beetles are everywhere! They might be hidden, but I bet they're all around us right now! "
    n "We might finish this activity sooner than you think, Keitaro. "

    show natsumi thinking2 at left2
    voice audio.natsumi_v_thinking1
    n "Here, let me try to look over here..."

    hide keitaro2_swim
    hide keitaro2 confused1
    hide keitaro_camera2
    show keitaro_swim at right2
    show keitaro_camera1 at right2
    show keitaro smile1 at right2
    k "{i}(Looks like Natsumi is having lots of fun! It’s nice to see him enjoying like this…){/i}"
    k "{i}(This might be an activity but I can’t help just feeling so relaxed when I’m around Natsumi like this. It almost feels like a date...){/i}"

    show natsumi_swim2 at right3
    show natsumi thinking2 at right3
    show keitaro_swim at left3
    show keitaro normal1 at left3
    show keitaro_camera1 at left3
    with move

    hide natsumi_swim2
    hide natsumi thinking2
    show natsumi2_swim2 at right3
    show natsumi2 thinking1 at right3
    voice audio.natsumi_v_thinking3b
    n "Hmm… That’s weird. Usually there should be some feeding on the tree saps here…"

    hide keitaro_swim
    hide keitaro_camera1
    hide keitaro normal1
    show keitaro2_swim at left3
    show keitaro_camera2 at left3
    show keitaro2 confused1 at left3
    voice audio.keitaro_v_thinking5b
    k "Is there a specific type of beetle we’re looking for?"

    hide natsumi2_swim2
    hide natsumi2 thinking1
    show natsumi_swim2 at right3
    show natsumi confident1 at right3
    voice audio.natsumi_v_denial1
    n "Not really, but I think a big, colorful one would be the perfect subject!"
    n "Imagine how lucky we’d be to find something as unique as that for our photo! "

    hide natsumi_swim2
    hide natsumi confident1
    show natsumi2_swim2 at right3
    show natsumi2 talking1 at right3
    voice audio.natsumi_v_idea1
    n "I could look over there by the bushes, but the lighting might be too dark and it might be too cramped."
    n "The rulebook did state that the photo should be well lit and at a proper angle, after all. "

    hide keitaro_swim
    hide keitaro worry1
    hide keitaro_camera1
    show keitaro2_swim at left3
    show keitaro2 thinking1 at left3
    show keitaro_camera2 at left3
    voice audio.keitaro_v_thinking1
    k "Um… Natsumi, the scoutmasters probably won't mind all the technical details as long as the photo looks good."

    hide natsumi2_swim2
    hide natsumi2 talking1
    show natsumi_swim2 at right3
    show natsumi talking1 at right3
    voice audio.natsumi_v_unsure1
    n "Well maybe we could at least try to get an interesting action shot! Like a beetle in flight!"

    hide natsumi_swim2
    hide natsumi talking1
    show natsumi2_swim2 at right3
    show natsumi2 talking2 at right3
    voice audio.natsumi_v_but4
    n "But then again… beetles usually fly at dusk in search of mates, and we don't have time for that now. "

    show keitaro2 talking2 at left3
    voice audio.keitaro_v_agree2
    k "A-And we'd have to be really quick ourselves to take a picture like that!"
    k "You know, Natsumi, maybe we should just keep it simple! "

    show natsumi2 surprised1 at right3
    voice audio.natsumi_v_surprised1a
    n "O-Oh…! Did I go overboard again?"

    show keitaro2 compassion3 at left3
    voice audio.keitaro_v_agree6a
    k "Y-Yeah, kinda…"

    show natsumi2 sigh1 at right3
    voice audio.natsumi_v_sigh1
    n "*sigh* I keep getting carried away by my own standards..."

    $ shuffle_menu()
    $ working = False
    menu:
        n "*sigh* I keep getting carried away by my own standards...{fast}"
        "Just hunt for it like you usually would.":
            $ working = True
            $ score_natsumi += 2
            hide keitaro2_swim
            hide keitaro2 compassion3
            hide keitaro_camera2
            show keitaro_swim at left3
            show keitaro talking1 at left3
            show keitaro_camera1 at left3
            voice audio.keitaro_v_natsumi1
            k "Just hunt for the beetles like you usually would, Natsumi~"

            show keitaro smile1 at left3
            k "Remember what it was like, hunting for these cool, little insects back then! It must've been a lot of fun, right?"

            hide natsumi2_swim2
            hide natsumi2 sigh1
            show natsumi_swim2 at right3
            show natsumi talking1 at right3
            voice audio.natsumi_v_agree3a
            n "You’re right, Keitaro. If I see it that way, I could enjoy this a lot better!"
        "You don't always need to follow any standards.":
            $ working = True
            $ score_natsumi += 1
            hide keitaro2_swim
            hide keitaro2 compassion3
            hide keitaro_camera2
            show keitaro_swim at left3
            show keitaro compassion2 at left3
            show keitaro_camera1 at left3
            voice audio.keitaro_v_compassion10
            k "It’s alright, Natsumi. You can forget all about rules and guidelines for now."

            show keitaro talking2 at left3
            k "You just need to remember how you used to enjoy when you used to hunt for beetles like this!"

            hide natsumi2_swim2
            hide natsumi2 sigh1
            show natsumi_swim2 at right3
            show natsumi compassion1 at right3
            voice audio.natsumi_v_agree8d
            n "You’re totally right about that, Keitaro. "
        "The point of this activity is to have fun.":
            $ working = True
            $ score_natsumi -= 1
            hide keitaro2_swim
            hide keitaro2 compassion3
            hide keitaro_camera2
            show keitaro_swim at left3
            show keitaro thinking2 at left3
            show keitaro_camera1 at left3
            voice audio.keitaro_v_well1
            k "Well, I know you can loosen up a little, Natsumi. This activity is for fun, after all."

            show natsumi2 panic1 at right3
            voice audio.natsumi_v_panic2
            n "Ah, you’re right about that, Keitaro… "
        "You're pressured by the activity.":
            $ working = True
            $ score_natsumi -= 1
            show keitaro2 talking2 at left3
            voice audio.keitaro_v_natsumi2
            k "You don’t have to feel pressured just because this is an activity, Natsumi."

            show natsumi2 sad1 at right3
            voice audio.natsumi_v_i2
            n "I know, Keitaro. I’m sorry…"

            hide keitaro2_swim
            hide keitaro2 talking2
            hide keitaro_camera2
            show keitaro_swim at left3
            show keitaro thinking2 at left3
            show keitaro_camera1 at left3
            voice audio.keitaro_v_thinking5a
            k "Just think of it as part of the vacation we're supposed to enjoy."

    hide natsumi2_swim2
    hide natsumi2 panic1
    hide natsumi2 sad1
    show natsumi_swim2 at right3
    show natsumi sad2 at right3
    voice audio.natsumi_v_apology2
    n "I’m sorry again for acting that way. I was just reminded by how my brother would do things whenever we did stuff like this together… "

    show keitaro confused1 at left3
    voice audio.keitaro_v_oh4
    k "O-Oh? Did your brother collect beetles with you too?"

    show natsumi talking1 at right3
    voice audio.natsumi_v_agree3a
    n "Yeah, actually he was the one who got me interested in bug-hunting in the first place!"
    n "He knew exactly where to hunt and he’d always find really rare ones too! I was always so amazed by him... "

    show natsumi thinking1 at right3
    voice audio.natsumi_v_thinking3a
    n "I guess I was just trying to impress you like my older brother did with me back then."

    hide keitaro_swim
    hide keitaro confused1
    hide keitaro_camera1
    show keitaro2_swim at left3
    show keitaro_camera2 at left3
    show keitaro2 talking2 at left3
    voice audio.keitaro_v_well1
    k "You’ve mentioned about your big brother a couple of times now, Natsumi. From the way you talk about him, you two seem really close."

    show natsumi talking2 at right3
    voice audio.natsumi_v_conjunction2a
    n "Ah, well, that's because we were, Keitaro. When we were younger, my parents always said nothing could tear Naoto and me apart."

    hide keitaro2_swim
    hide keitaro2 talking2
    hide keitaro_camera2
    show keitaro_swim at left3
    show keitaro_camera1 at left3
    show keitaro talking2 at left3
    voice audio.keitaro_v_oh4
    k "Oh, so your brother's name is Naoto. His name sounds pretty close to yours!"
    k "Are you guys alike in person too?"

    show natsumi relief1 at right3
    voice audio.natsumi_v_denial1
    n "Not really, Keitaro. Naoto is the life of the party wherever he goes. And unlike me, he excels in everything he wants to do very quickly as well. "
    n "Growing up, I always wanted to be as well rounded as he was. "

    hide keitaro_swim
    hide keitaro talking2
    hide keitaro_camera1
    show keitaro2_swim at left3
    show keitaro2 confused1 at left3
    show keitaro_camera2 at left3
    voice audio.keitaro_v_thinking5b
    k "Where is he now, though? And why isn’t he in Camp Buddy with you?"

    hide natsumi_swim2
    hide natsumi relief1
    show natsumi2_swim2 at right3
    show natsumi2 thinking1 at right3
    voice audio.natsumi_v_thinking2a
    n "Ah, he's just gotten so busy with his own life… He moved out a long time ago to study in the city. And that was way before I even started attending Camp Buddy."

    show keitaro2 talking2 at left3
    voice audio.keitaro_v_isee1
    k "Oh, I see…"

    hide natsumi2_swim2
    hide natsumi2 thinking1
    show natsumi_swim2 at right3
    show natsumi compassion1 at right3
    voice audio.natsumi_v_conjunction1
    n "You’re probably right about just enjoying this beetle hunt! I mean, my brother and I never had rulebooks or anything when we did this before!"

    hide keitaro2_swim
    hide keitaro2 talking2
    hide keitaro_camera2
    show keitaro_swim at left3
    show keitaro laugh2 at left3
    show keitaro_camera1 at left3
    voice audio.keitaro_v_laugh1
    k "Haha! That’s right, Natsumi~!"

    show natsumi surprised1 at right3
    voice audio.natsumi_v_cringe1a
    n "*gasp* "

    show natsumi excited1 at right3
    voice audio.natsumi_v_keitaro7
    n "K-Keitaro…! "

    show keitaro confused1 at left3
    voice audio.keitaro_v_surprised6
    k "Huh?"

    show natsumi awkward4 at right3
    voice audio.natsumi_v_shh1a
    n "D-Don’t move a muscle. "

    show natsumi_swim2 at center
    show natsumi serious1 at center
    with move

    show keitaro confused2 at left3
    voice audio.keitaro_v_natsumi2
    k "W-What’s wrong, Natsumi?"

    play sound camerashot
    show keitaro surprised1 at left3
    voice audio.keitaro_v_surprised1b
    k "Wah!" with flash

    hide keitaro_swim
    hide keitaro surprised1
    hide keitaro_camera1
    show keitaro2_swim at left3
    show keitaro2 talking2 at left3
    show keitaro_camera2 at left3
    voice audio.keitaro_v_natsumi1
    k "N-Natsumi, why did you take a picture of me?"

    show natsumi talking1 at center
    voice audio.natsumi_v_unsure1d
    n "Well, just look what I found on your shoulder!"

    show cg_fade at truecenter
    show fx_natsumi4b at fx_pos with dissolve

    voice audio.natsumi_v_laugh2
    n "Haha, this little guy fell from the tree tops! Luckily, he landed right on you, Keitaro!"

    voice audio.keitaro_v_amazed2
    k "Whoa! I didn’t notice that at all! This is... a stag beetle, right? "

    voice audio.natsumi_v_agree3a
    n "Yep! A male one too! The one we saw on our first camping trip was a female."

    voice audio.keitaro_v_amazed1
    k "Wow… Its horns are so big! Won’t he bite you?"

    voice audio.natsumi_v_denial1
    n "Oh, not at all, Keitaro! They’re actually mostly harmless~"

    voice audio.natsumi_v_thinking3a
    n "They only use their jaws to wrestle with other male beetles over territory or females during breeding season~"
    n "I still can’t believe the subject for our photo literally fell out of the sky, Keitaro!"

    voice audio.keitaro_v_laugh1
    k "Haha, I guess beetles like the easygoing Natsumi too~!"

    hide cg_fade
    hide fx_natsumi4b
    with dissolve

    show natsumi_swim2 at right3
    show natsumi laugh1 at right3
    with move

    voice audio.natsumi_v_laugh2
    n "I guess things do come naturally when you’re having fun, huh?"

    hide keitaro2_swim
    hide keitaro2 talking2
    hide keitaro_camera2
    show keitaro_swim at left3
    show keitaro confused1 at left3
    show keitaro_camera1 at left3
    voice audio.keitaro_v_thinking1
    k "Do you think this photo is good enough for us both to earn the photography badge, though?"

    show natsumi talking1 at right3
    voice audio.natsumi_v_agree4a
    n "I definitely think so! But, just to be sure, why don’t we take a few extra shots? "

    show keitaro talking1 at left3
    voice audio.keitaro_v_sure1
    k "Sure thing~!"

    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    scene cg black with fade
    k "{i}Natsumi and I continued to take tons of photos around the forest until we almost ran out of film.{/i}"
    k "{i}Before we knew it, it was already sunset, and we'd spent the entire day just taking photos and enjoying ourselves almost a little too much.{/i}"
    scene cg black with fade
    $ time_transition_day_to_sunset()
    scene cg black with fade
    k "{i}By the time we came back from the woods, we had hours' worth of pictures to give to Scoutmaster Yoshi for our badge!{/i}"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_beach_sunset
    $ location = location_beach
    show screen location
    show screen timeline
    show screen quick_menu
    play music beachside_day loop
    play bgsound sfxloop_wavesnight loop

    show natsumi_swim2 at left
    show natsumi talking1 at left
    show keitaro_swim at center
    show keitaro normal1 at center
    show keitaro_camera1 at center
    show yoshinori_swim at right
    show yoshinori normal1 at right
    voice audio.natsumi_v_yoshinori1
    n "Scoutmaster Yoshi! We’re done with our activity!"

    show yoshinori talking2 at right
    voice audio.yoshinori_v_surprised4a
    yo "Oh! Welcome back, boys! What badge were you trying to earn?"

    show keitaro laugh1 at center
    voice audio.keitaro_v_laugh1
    k "We decided to try and earn the photography badge, sir! "

    show yoshinori talking1 at right
    voice audio.yoshinori_v_agree2b
    yo "Haha, of course! I’m not surprised at all! "

    show yoshinori talking1 at right
    voice audio.yoshinori_v_conjunction4a
    yo "I’d actually made the photography badge with you in mind, Keitaro! "
    yo "Although, I am a bit surprised that you decided to join Keitaro on this activity, Natsumi! "

    show natsumi talking2 at left
    voice audio.natsumi_v_conjunction2
    n "The photography badge was one of the badges I didn't have yet, sir. I figured this would be the perfect time to try and earn it with someone as experienced as Keitaro!"

    show yoshinori talking1 at right
    voice audio.yoshinori_v_isee1
    yo "I see! Then, let’s see what kind of photos you boys were able to take!"

    show keitaro_swim at right
    show keitaro normal1 at right
    show keitaro_camera1 at right
    with move

    show keitaro_swim at center
    show keitaro talking1 at center
    show keitaro_camera1 at center
    with move

    voice audio.keitaro_v_goro2
    k "Here you go, sir!"

    show yoshinori surprised1 at right
    voice audio.yoshinori_v_surprised1b
    yo "Oh, wow! The quality of these pictures is fantastic!"
    yo "But this has to be the best one of the bunch!"

    show cg_fade at truecenter
    show fx_natsumi4a at fx_pos
    with dissolve

    voice audio.keitaro_v_oh3
    k "Oh! That’s the one Natsumi took!"

    voice audio.yoshinori_v_amazed3
    yo "Whoa! Now I didn’t expect that!"
    yo "It looks you followed all the guidelines from the Camp Buddy Badge Earning Manual, Natsumi!"

    voice audio.yoshinori_v_thinking1
    yo "The angle, lighting and especially the focus on this photo is exactly how it was described in the rulebook!"

    voice audio.natsumi_v_surprised2
    n "O-Oh, this is actually the first photo I took for the activity, sir."

    hide fx_natsumi4a
    hide cg_fade
    with dissolve

    show yoshinori laugh1 at right
    voice audio.yoshinori_v_laugh2
    yo "Now that’s an even bigger surprise, haha! I was so sure you stuck to the rules like usual on this one!"

    hide natsumi_swim2
    hide natsumi talking2
    show natsumi2_swim2 at left
    show natsumi2 compassion5 at left
    voice audio.natsumi_v_surprised4b
    n "Ah, not this time, sir…!"

    show yoshinori talking3 at right
    voice audio.yoshinori_v_conjunction2c
    yo "Either way, I can definitely say that you boys earned this badge!"

    show cg_fade at truecenter
    show fx_badge_photo at fx_pos
    with dissolve

    voice audio.keitaro_v_amazed2
    k "Oh, wow! My first ever badge! "

    voice audio.natsumi_v_impressed1
    n "And it’s a limited edition one too! Thank you so much, Scoutmaster Yoshi!"

    voice audio.yoshinori_v_impressed2
    yo "You boys did a great job! Thank you for participating in the activity!"

    voice audio.keitaro_v_natsumi1
    k "Natsumi, you’ve gotta show me how to pin this onto my uniform later!"

    voice audio.natsumi_v_agree4a
    n "Of course! You might need your own sash soon too, Keitaro!"

    hide fx_badge_photo
    hide cg_fade
    with dissolve

    hide natsumi2_swim2
    hide natsumi2 compassion5
    show natsumi_swim2 at left
    show natsumi normal1 at left
    show yoshinori talking1 at right
    voice audio.yoshinori_v_celebrate2
    yo "Congratulations! You two are the first to complete the badge-earning activity today! "
    yo "I hope you two had fun while doing it!"

    show keitaro laugh1 at center
    voice audio.keitaro_v_laugh2
    k "We sure did! Right, Natsumi?"

    show natsumi talking1 at left
    voice audio.natsumi_v_yeah1
    n "Y-Yeah…! "

    show yoshinori laugh1 at right
    voice audio.yoshinori_v_thinking1
    yo "I think everyone else should be finished with their activities by now! I’ll just go and check up on them!"
    yo "Aiden is already cooking dinner as well, so you boys are free to relax until then!"

    show natsumi talking4 at left
    voice audio.natsumi_v_surprised1
    n "Oh, if you want, sir, I can go and help Sir Aiden cook! I’m sure he could use a hand with all the prepwork!"

    show yoshinori talking1 at right
    voice audio.yoshinori_v_compliment1a
    yo "Excellent idea, Natsumi! I’m actually in a bit of a rush to conclude the activity because Aiden is expecting me to help him tonight."

    show natsumi talking1 at left
    voice audio.natsumi_v_relief1
    n "I don’t mind covering for you, sir!"

    show yoshinori talking2 at right
    voice audio.yoshinori_v_impressed2
    yo "I knew I could count on you, Natsumi! "

    show natsumi talking1 at left
    voice audio.natsumi_v_agree7a
    n "Yes, sir! I won’t let you down!"

    show yoshinori talking1 at right
    voice audio.yoshinori_v_goodbye1
    yo "Now, if you don’t mind, I’ll take my leave now and make sure everyone’s back in time for dinner! See you boys later!"

    hide yoshinori_swim
    hide yoshinori talking1
    with dissolve

    show natsumi_swim2 at left2
    show natsumi talking2 at left2
    show keitaro_swim at right2
    show keitaro normal1 at right2
    show keitaro_camera1 at right2
    with move

    hide natsumi_swim2
    hide natsumi talking2
    show natsumi2_swim2 at left2
    show natsumi2 awkward1 at left2
    voice audio.natsumi_v_keitaro2
    n "Keitaro, I know what you're gonna say, but I promise I’m not feeling tired at all this time!"

    show keitaro laugh1 at right2
    voice audio.keitaro_v_laugh2
    k "Oh, haha! I wasn’t gonna say anything! I really don’t mind helping Sir Aiden with cooking dinner~!"

    show natsumi2 confused1 at left2
    voice audio.natsumi_v_confused3a
    n "Eh? You’re gonna help too, Keitaro?"

    show keitaro talking1 at right2
    voice audio.keitaro_v_agree4b
    k "Of course, Natsumi. I don't have anything else to do right now, and I'm not tired yet either."

    show natsumi2 relief4 at left2
    voice audio.natsumi_v_relief2
    n "Phew… I was so worried you’d think I was overworking again."

    show keitaro compassion1 at right2
    voice audio.keitaro_v_compassion8
    k "Well, you did tell me you were trying to find some balance this morning~ So, I understand. "
    k "Besides, we just had a really relaxing time taking photos in the woods together. "

    show keitaro talking1 at right2
    voice audio.keitaro_v_rush2
    k "Now, let’s go and help Sir Aiden out!"

    show natsumi2 talking1 at left2
    voice audio.natsumi_v_agree5a
    n "Alright!"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.pause (2.0, hard=True)

    scene bg_beach_sunset_tent_nofire with fade
    $ location = location_beach
    show screen location
    show screen timeline
    show screen quick_menu
    play music beachside_day loop
    play bgsound sfxloop_wavesnight loop

    show aiden_swim at left
    show aiden normal1 at left
    show natsumi_swim2 at center
    show natsumi talking4 at center
    show keitaro_swim at right
    show keitaro normal1 at right
    voice audio.natsumi_v_reportingforduty2
    n "Reporting for duty, sir!"

    show aiden surprised1 at left
    voice audio.aiden_v_amazed3b
    a "Whoa! You two finished with your activity already?"

    show natsumi talking1 at center
    voice audio.natsumi_v_agree7a
    n "Yes, sir! Keitaro and I were hoping could help you a little with preparing dinner!"

    show aiden thinking1 at left
    voice audio.aiden_v_thinking1
    a "Usually, I'd turn you boys down on that offer, but I really do need a few helping hands with tonight’s dish!"

    show keitaro talking1 at right
    voice audio.keitaro_v_oh4
    k "Oh, what are you cooking, sir?"

    show aiden confident2 at left
    voice audio.aiden_v_todayspecial2
    a "Beef and potato stew~! I figured it’d be nice to have something special for tonight!"

    show keitaro amazed1 at right
    voice audio.keitaro_v_amazed3
    k "Wahhh~ That sounds really yummy!"

    show aiden talking2 at left

    a "I know, right? Though, I’ve only just started cutting up the meat, and there’s still a lot of the vegetables I haven’t even prepped yet."

    show natsumi surprised1 at center
    voice audio.natsumi_v_thinking2a
    n "I can help you with the cutting, sir!"

    show aiden laugh2 at left
    voice audio.aiden_v_laugh2
    a "Hehe, I won’t say no to that~ "

    show keitaro talking2 at right
    voice audio.keitaro_v_thinking1
    k "Ah, and it doesn't look like there's a campfire yet, sir! I can light one up for you!"

    show aiden talking1 at left
    voice audio.aiden_v_agree2a
    a "Sure thing, buddy! That’d be really helpful!"

    show natsumi talking1 at center
    voice audio.natsumi_v_keitaro1
    n "Keitaro, there’s some firewood Scoutmaster Yoshi and I gathered this morning around the scoutmaster's tent. You can just use those!"

    show keitaro talking1 at right
    voice audio.keitaro_v_agree5a
    k "Alright, Natsumi!"

    hide keitaro_swim
    hide keitaro talking1
    with dissolve

    show aiden_swim at left2
    show aiden confused1 at left2
    show natsumi_swim2 at right2
    show natsumi normal1 at right2
    with move

    voice audio.aiden_v_thinking1
    a "Hey, are you sure you’re not pushing yourself again with these chores, dude?"

    show natsumi talking4 at right2
    voice audio.natsumi_v_denial1
    n "Oh, not at all, sir! I got to relax doing the badge-earning activity today, so I’m not too tired at all. "

    show aiden laugh1 at left2
    voice audio.aiden_v_laugh1
    a "Haha, that doesn’t sound like you at all, Natsumi! But I have kinda noticed you've learned to loosen up a little ever since you and Keitaro started getting close."

    hide natsumi_swim2
    hide natsumi talking4
    show natsumi2_swim2 at right2
    show natsumi2 confused3 at right2
    voice audio.natsumi_v_doubt1
    n "A-Ah, really, sir…? I hope that’s not a bad thing…"

    hide aiden_swim
    hide aiden laugh1
    show aiden2_swim at left2
    show aiden2 relief1 at left2
    voice audio.aiden_v_disagree2
    a "Of course not! "
    a "It's just always been kinda strange to me how busy you always are with chores around the camp! You’re basically camp staff by now!"

    show natsumi2 thinking3 at right2
    voice audio.natsumi_v_unsure1a
    n "W-Well, it’s nothing compared to all the tasks you’re in charge of here at camp, sir!"

    hide aiden2_swim
    hide aiden2 relief1
    show aiden_swim at left2
    show aiden talking1 at left2
    voice audio.aiden_v_thinking3a
    a "Well, that’s because it’s my job! They hired me for that! "

    show aiden laugh2 at left2
    voice audio.aiden_v_laugh1
    a "Your job as a scout is to enjoy your stay here with us~ "

    hide natsumi2_swim2
    hide natsumi2 thinking3
    show natsumi_swim2 at right2
    show natsumi compassion1 at right2
    voice audio.natsumi_v_i2
    n "Ah…! It's just I get so inspired seeing you fulfill your duties all the time no matter how hard it gets, sir."
    n "You're my role model when it comes to hard work!"

    show aiden playful2 at left2
    voice audio.aiden_v_natsumi10
    a "Oho~ So, I’m a ‘model’ now too? "

    show natsumi confident1 at right2
    voice audio.natsumi_v_agree7a
    n "Yes, sir! Sometimes, I just can’t help but wonder how you can stay motivated for so long and work so hard…!"

    show aiden talking1 at left2
    voice audio.aiden_v_conjunction2a
    a "Well, if there's one thing I can say for sure, it's that I love seeing people smile when they enjoy what I've worked hard for!"
    a "Some people might think I’m just doing this because this is my job, but that’s not it at all!"

    hide aiden_swim
    hide aiden talking1
    show aiden2_swim at left2
    show aiden2 talking1 at left2
    voice audio.aiden_v_conjunction5a
    a "I do it because I love doing it! It makes me and the people around me happy!"

    hide aiden2_swim
    hide aiden2 talking1
    show aiden_swim at left2
    show aiden grin1 at left2
    voice audio.aiden_v_atyourservice1
    a "I think that’s the main reason I enjoy my work here so much!"

    show aiden compassion1 at left2
    voice audio.aiden_v_unsure3b
    a "It's gotta be why you do it too, right, Natsumi?"

    hide natsumi_swim2
    hide natsumi confident1
    show natsumi2_swim2 at right2
    show natsumi2 thinking1 at right2
    voice audio.natsumi_v_surprised4b
    n "Ah…"

    show aiden_swim at left
    show aiden normal1 at left
    show natsumi2_swim2 at center
    show natsumi2 thinking1 at center
    with move

    show keitaro_swim at right
    show keitaro talking1 at right
    with dissolve

    voice audio.keitaro_v_goro2
    k "I’ve got the firewood, sir!"

    show aiden grin1 at left
    voice audio.aiden_v_celebrate1
    a "Ah, great! Natsumi and I just finished chopping up the veggies~"
    a "You two can set up the fire while I season the meat!"

    show keitaro_swim at p5_5
    show keitaro smile2 at p5_5
    show natsumi2_swim2 at p5_4
    show natsumi2 normal1 at p5_4
    with move

    hide natsumi2_swim2
    hide natsumi2 normal1
    show natsumi_swim2 at p5_4
    show natsumi awkward1 at p5_4
    voice audio.keitaro_v_laugh4
    k "Hehe~ Let’s get this campfire started!"

    voice audio.natsumi_v_agree5a
    n "R-Right…!"

    scene cg black with fade
    k "{i}I noticed Natsumi was a little quiet while we were preparing the campfire together, and I wondered if something was on his mind.{/i}"
    k "{i}As soon as everything was ready, Sir Aiden began cooking while Natsumi and I prepared the dining area.{/i}"
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    $ renpy.pause (2.0, hard=True)
    k "{i}Once we were finally done, everyone was called to dinner and we all ate Sir Aiden's delicious stew by the warm fireside.{/i}"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)
    $ time_transition_sunset_to_night()
    scene cg black with fade
    $ renpy.pause (1.0, hard=True)

    scene bg_beach_night_tent with fade
    $ location = location_beach
    $ time = timeline_timenight
    show screen location
    show screen timeline
    show screen quick_menu
    play music beachside_night loop
    play bgsound sfxloop_wavesnight loop

    show hiro_sleep at p5_1
    show hiro normal1 at p5_1
    show yoichi_sleep at p5_2
    show yoichi sleep1 at p5_2
    show keitaro_sleep at p5_3
    show keitaro normal1 at p5_3
    show natsumi_sleep at p5_4
    show natsumi normal1 at p5_4
    show hunter_sleep at p5_5
    show hunter normal1 at p5_5

    yi "*BUUUUUUURRRRRP*"

    show yoichi playful3 at p5_2
    voice audio.yoichi_v_hah2
    yi "Hah! Finally some good food! Buttcheeks really hit the spot with this beef stew!"

    show hiro angry1 at p5_1
    voice audio.hiro_v_hey2
    hi "Hey, yesterday’s barbecue was just as good, Wolfboy! Can't you just say you like the food?"

    show yoichi confused3 at p5_2
    voice audio.yoichi_v_confused1
    yi "Weren’t you listening, Torch-head? How is that not a compliment?!"

    hide hunter_sleep
    hide hunter normal1
    show hunter2_sleep at p5_5
    show hunter2 sigh2 at p5_5
    voice audio.hunter_v_sigh4
    hu "*sigh* Let’s talk about something else before these two start arguing again…"

    show keitaro talking1 at p5_3
    voice audio.keitaro_v_oh3
    k "Oh, that’s right, guys! It's about time we show the badges we got! Let’s start with Hunter!"

    hide hunter2_sleep
    hide hunter2 sigh2
    show hunter_sleep at p5_5
    show hunter surprised1 at p5_5
    voice audio.hunter_v_surprised2
    hu "Oh, me?"

    show cg_fade at truecenter
    show fx_badge_art at fx_pos
    with dissolve

    voice audio.hunter_v_laugh2
    hu "I got the art badge in my activity. I thought it would be nice to try and sketch up the ocean scenery!"

    voice audio.hiro_v_amazed2
    hi "Oh, wow! I didn’t know you could draw, Hunter."

    voice audio.hunter_v_conjunction4b2
    hu "A-Ahh well, I’ve been doing it ever since I was a kid… "

    voice audio.natsumi_v_laugh1
    n "Haha, I do see Hunter scribbling sometimes in the corner. I actually thought he was just writing then."

    hide cg_fade
    hide fx_badge_art
    with dissolve

    show hiro playful1 at p5_1
    voice audio.hiro_v_sooo1
    hi "So, you think you guys are the only ones with talent, huh~? Well, check this out!"

    show cg_fade at truecenter
    show fx_badge_muscle at fx_pos
    with dissolve

    voice audio.yoichi_v_apology4
    yi "You mean this stupid muscle badge Sheriff Brokeback gave us?"

    voice audio.hiro_v_hey3
    hi "H-Hey! You totally ruined my surprise, you stupid Wolfboy!"

    voice audio.keitaro_v_surprised6
    k "Huh? Yoichi and Hiro went for the same badge?"

    voice audio.natsumi_v_impressed2
    n "W-Wait! Yoichi actually tried to join an activity?"
    n "After all these camps terms, this is actually the first time I’ve ever seen you earn a badge!"

    voice audio.yoichi_v_hey2
    yi "Hey! It’s not like I got it ‘cuz I wanted to! I was just working out when Sheriff saw me and gave me this dumb piece of cloth."

    voice audio.yoichi_v_annoyed2
    yi "And stupid Torch-head here kept bugging me to help him earn it too!"

    hide cg_fade
    hide fx_badge_muscle
    with dissolve

    show hiro angry1 at p5_1
    voice audio.hiro_v_hey2
    hi "Hey! I asked nicely, Wolfboy! Besides, when Keitaro said we’d show our badges after, I knew I had to surprise him with something!"

    hide keitaro_sleep
    hide keitaro talking1
    show keitaro2_sleep at p5_3
    show keitaro2 talking1 at p5_3
    voice audio.keitaro_v_agree2
    k "Yeah, I kinda expected you’d go for the cooking badge, Hiro. I was surprised you weren’t with Sir Aiden a while ago."

    show hiro laugh1 at p5_1
    voice audio.hiro_v_laugh1
    hi "See? No one saw it coming. You probably went for the photography badge, right Keitaro?"

    show cg_fade at truecenter
    show fx_badge_photo at fx_pos
    with dissolve

    voice audio.keitaro_v_oh3
    k "Ah, yes I did! In fact, Natsumi and I earned it together!"

    voice audio.hiro_v_amazed2
    hi "Oh, wow! I didn’t expect Natsumi to try and earn the same badge."

    voice audio.natsumi_v_unsure1
    n "Well, I already have most of the badges, Hiro… So I wanted to earn something new! And I've never really tried photography before."
    n "It’s a good thing Keitaro was there to guide me! "

    voice audio.keitaro_v_laugh2
    k "Haha! I have to admit, though, I kinda got carried away taking so many photos!"

    hide cg_fade
    hide fx_badge_photo
    with dissolve

    show hunter surprised1 at p5_5
    voice audio.hunter_v_surprised1
    hu "Oh! Can we see them, you guys?"

    hide keitaro2_sleep
    hide keitaro2 talking1
    show keitaro_sleep at p5_3
    show keitaro talking1 at p5_3
    voice audio.keitaro_v_sure1
    k "Sure, Hunter! They’re in my camera bag! I can show them to you guys tomorrow when the sun's up!"

    show natsumi thinking1 at p5_4
    voice audio.natsumi_v_thinking3a
    n "And it’s almost curfew too. We should probably head to the tents and get some rest!"

    show hiro talking2 at p5_1
    voice audio.hiro_v_conjunction2c
    hi "Well, I am kinda tired from working my muscles out today~"

    hide yoichi_sleep
    hide yoichi confused3
    show yoichi2_sleep at p5_2
    show yoichi2 playful3 at p5_2
    voice audio.yoichi_v_hah1
    yi "Heh. What muscles?"

    show hiro angry1 at p5_1
    voice audio.hiro_v_shush2c
    hi "Shut up, Wolfboy!"

    show keitaro talking1 at p5_3
    voice audio.keitaro_v_agree5a
    k "Haha, alright, guys. Let's turn in."

    show hunter confused3 at p5_5
    voice audio.hunter_v_confused3
    hu "Huh? Hold on, everyone… Is that Taiga coming out from our tent?"
    hu "What was he doing in there…?"

    hide yoichi2_sleep
    hide yoichi2 playful3
    show yoichi_sleep at p5_2
    show yoichi angry1 at p5_2
    voice audio.yoichi_v_hey2
    yi "Hey!"

    show natsumi_sleep at p6_4
    show natsumi confused1 at p6_4
    show hunter_sleep at p6_5
    show hunter confused3 at p6_5
    show yoichi_sleep at p6_2
    show yoichi angry1 at p6_2
    show hiro_sleep at p6_1
    show hiro compassion2 at p6_1
    show keitaro_sleep at p6_3
    show keitaro awkward1 at p6_3
    with move

    show taiga2_sleep at p6_6
    show taiga2 shy1 at p6_6
    with dissolve

    voice audio.taiga_v_surprised4a
    t "Oh, uh… Hi, guys!"

    hide keitaro_sleep
    hide keitaro awkward1
    show keitaro2_sleep at p6_3
    show keitaro2 confused1 at p6_3
    voice audio.keitaro_v_thinking5a
    k "What were you doing in our tent, Taiga? "

    show hiro angry1 at p6_1
    voice audio.hiro_v_suspicious1
    hi "You must be up to something again!"

    show taiga2 confused1 at p6_6
    voice audio.taiga_v_panic1
    t "N-No! Of course not…! We’re all friends now, remember?"

    show taiga2 thinking5 at p6_6
    t "I-I was actually just looking for you guys… I figured you’d be in your tent still."

    hide hiro_sleep
    hide hiro angry7
    show hiro2_sleep at p6_1
    show hiro2 annoyed2 at p6_1
    voice audio.hiro_v_sarcastic1
    hi "Oh really?"
    hi "Well, we’re here! So what did you want to talk about?"

    show taiga2 thinking4 at p6_6
    voice audio.taiga_v_i2
    t "I… um…"

    voice audio.taiga_v_conjunction2a
    t "Actually, I wanted to talk to Keitaro alone if that’s alright…"

    show keitaro2 confused2 at p6_3
    voice audio.keitaro_v_oh7
    k "Oh… Me?"

    show natsumi_sleep at p7_3a
    show natsumi confused1 at p7_3a
    show hunter_sleep at p7_4a
    show hunter confused3 at p7_4a
    show yoichi_sleep at p7_2a
    show yoichi angry1 at p7_2a
    show hiro2_sleep at p7_1a
    show hiro2 annoyed2 at p7_1a
    show keitaro2_sleep at p7_6a
    show keitaro2 confused2 at p7_6a
    show taiga2_sleep at p7_7a
    show taiga2 thinking3 at p7_7a
    with move

    voice audio.taiga2_v_conjunction3c
    t "It’s just… I’ve been thinking a lot about what you said during the sportsfest…"
    t "About how we should just be friends, and start over…"

    show taiga2 sad3 at p7_7a
    voice audio.taiga_v_i2
    t "I think… you were right. We did get off on the wrong foot…"
    t "Do you think we could really start over?"

    hide keitaro2_sleep
    hide keitaro2 confused2
    show keitaro_sleep at p7_6a
    show keitaro surprised1 at p7_6a
    voice audio.keitaro_v_doubt1
    k "R-Really? Of course, that’s all I wanted from the start! I knew we could be friends!"

    show taiga2 laugh3 at p7_7a
    voice audio.taiga2_v_gratitude1a2
    t "T-Thanks, Keitaro. I’ll see you guys around then."

    hide keitaro_sleep
    hide keitaro surprised1
    show keitaro2_sleep at p7_6a
    show keitaro2 confused1 at p7_6a
    voice audio.keitaro_v_oh4
    k "Oh… Are you sure you don’t wanna talk some more?"

    show taiga2 compassion4 at p7_7a
    voice audio.taiga2_v_disagree1a
    t "N-No! It’s alright…"

    hide keitaro2_sleep
    hide keitaro2 confused1
    show keitaro_sleep at p7_6a
    show keitaro compassion2 at p7_6a
    voice audio.keitaro_v_goodbye1
    k "R-Right! See you later, Taiga!"

    hide taiga2_sleep
    hide taiga2 compassion4
    with dissolve

    show natsumi_sleep at p5_4
    show natsumi confused1 at p5_4
    show hunter_sleep at p5_5
    show hunter confused3 at p5_5
    show yoichi_sleep at p5_2
    show yoichi angry1 at p5_2
    show hiro2_sleep at p5_1
    show hiro2 annoyed2 at p5_1
    show keitaro_sleep at p5_3
    show keitaro compassion2 at p5_3
    with move

    hide hunter_sleep
    hide hunter confused3
    show hunter2_sleep at p5_5
    show hunter2 thinking1 at p5_5
    voice audio.hunter_v_thinking3
    hu "That was… unexpected."

    hide hiro2_sleep
    hide hiro2 annoyed2
    show hiro_sleep at p5_1
    show hiro pout1 at p5_1
    voice audio.hiro_v_hmph2
    hi "Hmph! Something really, really feels off about him!"

    hide yoichi_sleep
    hide yoichi angry1
    show yoichi2_sleep at p5_2
    show yoichi2 angry2 at p5_2
    voice audio.yoichi_v_thinking1
    yi "That’s what I’ve been telling y’all. That little twerp is obviously up to something."

    hide natsumi_sleep
    hide natsumi confused1
    show natsumi2_sleep at p5_4
    show natsumi2 thinking1 at p5_4
    voice audio.natsumi_v_question1
    n "It’s true that it seems odd that Taiga would change his attitude so drastically…"

    hide keitaro_sleep
    hide keitaro compassion2
    show keitaro2_sleep at p5_3
    show keitaro2 compassion3 at p5_3
    voice audio.keitaro_v_well2
    k "Well, maybe Taiga is just adjusting to us being friends!"
    k "I’m just glad that Taiga said that – I think we can really get to be friends now!"

    hide hiro_sleep
    hide hiro pout1
    show hiro2_sleep at p5_1
    show hiro2 confused2 at p5_1
    voice audio.hiro_v_unimpressed2
    hi "Are you sure, Keitaro…?"

    hide keitaro2_sleep
    hide keitaro2 compassion3
    show keitaro_sleep at p5_3
    show keitaro laugh1 at p5_3
    voice audio.keitaro_v_agree1
    k "Yes! We just have to forget about the past! Taiga deserves a second chance, after all!"

    show natsumi2 thinking1 at p5_4
    voice audio.natsumi_v_iguess
    n "I guess Keitaro’s right! There’s no reason to harbor any more bad feelings if Taiga really is sorry for what he did."

    show yoichi2 thinking1 at p5_2
    voice audio.yoichi_v_annoyed5a2
    yi "Of course YOU’D say that, Mr. Perfect."

    hide natsumi2_sleep
    hide natsumi2 thinking1
    show natsumi_sleep at p5_4
    show natsumi talking1 at p5_4
    voice audio.natsumi_v_conjunction1
    n "At any rate, it's already curfew for us. We should head inside the tent before the scoutmasters catch us."

    show keitaro talking1 at p5_3
    voice audio.keitaro_v_agree5a
    k "Alright!"

    scene cg black with fade
    k "{i}It’s really nice that Taiga and I were finally able to be friends!{/i}"
    k "{i}I was worried after the way he acted at the sports festival that he wouldn’t change…{/i}"
    k "{i}But I’m glad he was able to let go of the past! {/i}"
    k "{i}Now, I just need to let it go as well, and we can all move forward!{/i}"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_tent_night_camping with fade
    $ location = location_beach
    show screen location
    show screen timeline
    show screen quick_menu
    play music beachside_night loop

    show hunter_sleep at p5_1
    show hunter normal1 at p5_1
    show natsumi_sleep at p5_2
    show natsumi normal1 at p5_2
    show keitaro_sleep at p5_3
    show keitaro normal1 at p5_3
    show hiro2_sleep at p5_4
    show hiro2 tired3 at p5_4
    show yoichi_sleep at p5_5
    show yoichi normal1 at p5_5
    voice audio.hiro_v_thinking3c
    hi "Hmm… For some reason, I’m not sleepy yet. "

    show hunter smile1 at p5_1
    voice audio.hunter_v_conjunction2b
    hu "And it’s actually much warmer and cozier tonight."

    show keitaro talking1 at p5_3
    voice audio.keitaro_v_agree1
    k "Yeah, summer weather's really weird, huh Hunter?"

    show yoichi angry5 at p5_5
    voice audio.yoichi_v_argh1
    yi "Gah! I can’t sleep like this!"

    hide yoichi_sleep
    hide yoichi angry5
    show yoichi_undie at p5_5
    show yoichi angry5 at p5_5
    with dissolve

    hide natsumi_sleep
    hide natsumi normal1
    show natsumi2_sleep at p5_2
    show natsumi2 angry1 at p5_2
    voice audio.natsumi_v_yoichi2
    n "Y-Yoichi…! Why are you stripping down?"

    show yoichi playful1 at p5_5
    voice audio.yoichi_v_sarcastic2
    yi "'Cuz it's too hot to sleep in clothes! Duh!"

    hide hiro2_sleep
    hide hiro2 tired3
    show hiro_sleep at p5_4
    show hiro angry4 at p5_4
    voice audio.hiro_v_ugh2
    hi "Eew! Get away from me, Wolfboy! You’re so sticky!"

    show yoichi angry4 at p5_5
    voice audio.yoichi_v_grr1
    yi "You guys already pushed me to the freakin’ corner here! You move!"

    show hunter talking2 at p5_1
    voice audio.hunter_v_conjunction4b1
    hu "Well, it’s still a little early to sleep anyway…. Do you guys wanna do anything else? Like play a game or something?"

    hide hiro_sleep
    hide hiro angry4
    show hiro2_sleep at p5_4
    show hiro2 tired2 at p5_4
    voice audio.hiro_v_thinking3a
    hi "Hmm… I kinda wanna go outside again to get a little fresh air. My tummy’s still rumbling from all that beef stew."

    hide yoichi_undie
    hide yoichi angry4
    show yoichi2_undie at p5_5
    show yoichi2 talking1 at p5_5
    voice audio.yoichi_v_agree9b
    yi "Yeah. I'll do anything to get out of this tent. I'll even play with Torch-head!"

    hide natsumi2_sleep
    hide natsumi2 angry1
    show natsumi_sleep at p5_2
    show natsumi talking2 at p5_2
    voice audio.natsumi_v_guys1a
    n "Guys, we can't go outside. It’s already way past curfew, and we can't just disobey one of the few rules Sir Goro set for us here."

    hide yoichi2_undie
    hide yoichi2 talking1
    show yoichi_undie at p5_5
    show yoichi angry5 at p5_5
    voice audio.yoichi_v_argh1
    yi "GAH! Curfew, schmurfew! Who even invented that lame idea, anyway?"

    show natsumi compassion2 at p5_2
    voice audio.natsumi_v_unsure1c
    n "Well, it’s for our own safety, Yoichi! We can’t compromise our health or have campers suddenly missing at night."
    n "If you’re really that bored, we can just write in Keitaro’s journal together just like the other night!"

    hide yoichi_undie
    hide yoichi angry5
    show yoichi2_undie at p5_5
    show yoichi2 annoyed4 at p5_5
    voice audio.yoichi_v_annoyed5a2
    yi "Ugh! No thanks! That sounds even more boring."

    hide natsumi_sleep
    hide natsumi compassion2
    show natsumi2_sleep at p5_2
    show natsumi2 thinking1 at p5_2
    voice audio.natsumi_v_idea1
    n "How about we take a look at all the photos Keitaro’s taken for the vacation so far? That should be interesting!"

    hide hunter_sleep
    hide hunter talking2
    show hunter2_sleep at p5_1
    show hunter2 normal1 at p5_1
    voice audio.hunter_v_thinking1
    hu "Hmm… But Keitaro said that it’s better to look at them once the sun's up for better light."

    show keitaro talking2 at p5_3
    voice audio.keitaro_v_agree1
    k "Yeah~ We can do that first thing in the morning! They're all just in my camera bag anyway~"

    hide hiro2_sleep
    hide hiro2 tired2
    show hiro_sleep at p5_4
    show hiro sigh1 at p5_4
    voice audio.hiro_v_sigh1
    hi "*sigh* I guess we just gotta stay in here, then. Keitaro, pull out your journal and-"

    show hunter2_sleep at p6_1
    show hunter2 surprised1 at p6_1
    show natsumi2_sleep at p6_2
    show natsumi2 surprised1 at p6_2
    show keitaro_sleep at p6_4
    show keitaro surprised1 at p6_4
    show hiro_sleep at p6_5
    show hiro surprised1 at p6_5
    show yoichi2_undie at p6_6
    show yoichi2 normal1 at p6_6
    with move

    show yoshinori_swim at p6_3
    show yoshinori talking1 at p6_3
    with dissolve

    voice audio.yoshinori_v_campers1a
    yo "Hey, campers! "

    voice audio.hunter_v_surprised1
    hu "Oh! Scoutmaster Yoshi! "

    show yoshinori laugh1 at p6_3
    voice audio.yoshinori_v_laugh2
    yo "I hope you guys still have some spare energy left! ‘Cuz we’re gonna have a little activity tonight for a job well done these past two days!"

    show keitaro confused1 at p6_4
    voice audio.keitaro_v_yoshinori3
    k "Is that why you're still in swimwear, sir? "

    show yoshinori laugh2 at p6_3
    voice audio.yoshinori_v_laugh1
    yo "Haha, well I wanted to invite you boys for a little night swimming! The waves are calm and the sky is so starry and clear! "
    yo "And I just thought it’d be nice to have a little late-night fun!"

    show hiro amazed1 at p6_5
    voice audio.hiro_v_amazed2
    hi "Oh, wow! That sounds awesome! Count me in! "

    show yoichi2 playful3 at p6_6
    voice audio.yoichi_v_hah2
    yi "Hah! Who knew you could be cool for once, Sheriff Brokeback? "

    hide hunter2_sleep
    hide hunter2 surprised1
    show hunter_sleep at p6_1
    show hunter smile1 at p6_1
    voice audio.hunter_v_thinking1
    hu "I think it'd be great to get some fresh air tonight too."

    show natsumi2 shy1 at p6_2
    voice audio.natsumi_v_yoshinori3
    n "H-Hold on, Scoutmaster Yoshi… Didn’t Sir Goro tell us night swimming wasn’t allowed?"
    n "A-And it’s way past curfew as well…"

    hide yoshinori_swim
    hide yoshinori laugh2
    show yoshinori2_swim at p6_3
    show yoshinori2 talking1 at p6_3
    voice audio.yoshinori_v_conjunction8a
    yo "Well, it’ll be our little secret! Besides, it’s just the few of us~! "

    show natsumi2 sad2 at p6_2
    voice audio.natsumi_v_unsure3
    n "A-Are you sure about this, Scoutmaster Yoshi? W-We might get in a lot of trouble!"

    hide yoshinori2_swim
    hide yoshinori2 talking1
    show yoshinori_swim at p6_3
    show yoshinori talking1 at p6_3
    voice audio.yoshinori_v_natsumi1
    yo "Natsumi, if you’re worried about safety, please don’t. I will personally keep my eye on all of you while you guys have fun! "
    yo "And besides, Aiden and Yuri said they’d be stalling Sir Goro for the time being~"

    show yoshinori excited1 at p6_3
    voice audio.yoshinori_v_excited2
    yo "This is going to be fun, so come on! I’ll wait for you boys outside!"

    hide yoshinori_swim
    hide yoshinori excited1
    with dissolve

    show hunter_sleep at p5_1
    show hunter smile1 at p5_1
    show natsumi2_sleep at p5_2
    show natsumi2 worry1 at p5_2
    show keitaro_sleep at p5_3
    show keitaro normal1 at p5_3
    show hiro_sleep at p5_4
    show hiro excited1 at p5_4
    show yoichi2_undie at p5_5
    show yoichi2 normal1 at p5_5
    with move

    hide yoichi2_undie
    hide yoichi2 normal1
    show yoichi_undie at p5_5
    show yoichi relief4 at p5_5
    voice audio.yoichi_v_relief1
    yi "Man, this is exactly what I need! I can't wait to take a dip right now! "

    show hiro laugh2 at p5_4
    voice audio.hiro_v_ignored4
    hi "Hehe, me too, Wolfboy! Wanna race me to the water? Last one there's a rotten egg!"

    show yoichi excited1 at p5_5
    voice audio.yoichi_v_celebrate1
    yi "Oh, you're on, Torch-head! No way are you getting the first cannonball!"

    hide hiro_sleep
    hide hiro laugh2
    hide yoichi_undie
    hide yoichi excited1
    with dissolve

    show hunter worry1 at p5_1
    voice audio.hunter_v_wait2
    hu "H-Hey! Wait for me, guys…!"

    hide hunter_sleep
    hide hunter worry1
    with dissolve

    show natsumi2_sleep at left2
    show natsumi2 sad3 at left2
    show keitaro_sleep at right2
    show keitaro normal1 at right2
    with move

    n "..."

    show keitaro compassion3 at right2
    voice audio.keitaro_v_rush2
    k "Come on, Natsumi! It’ll be okay! Scoutmaster Yoshi is gonna be there to keep watch!"

    show natsumi2 sigh1 at left2
    voice audio.natsumi_v_sigh1
    n "*sigh* Alright… Let’s go get prepared, I guess."

    show keitaro surprised1 at right2
    voice audio.keitaro_v_oh3
    k "Oh! I should take pictures too! Let me just get my camera!"

    show keitaro_sleep at right
    show keitaro normal1 at right
    with move

    hide keitaro_sleep
    hide keitaro normal1
    show keitaro2_sleep at right
    show keitaro2 thinking1 at right
    k "..."

    show keitaro2 thinking2 at right
    voice audio.keitaro_v_thinking5a
    k "Hmm… I can’t find my camera bag. Do you see it over there, Natsumi?"

    show natsumi2 thinking1 at left2
    voice audio.natsumi_v_thinking2c
    n "Umm… no, Keitaro. But I’m sure it’s just in here somewhere."
    n "Besides, it might not be a good idea to bring that out."

    show natsumi2 sad2 at left2
    voice audio.natsumi_v_unsure1
    n "I mean we’re already bending the rules a little too much now. The flashes from your camera might catch Sir Goro’s attention and get us all in trouble. "

    hide keitaro2_sleep
    hide keitaro2 thinking2
    show keitaro_sleep at right
    show keitaro awkward1 at right
    voice audio.keitaro_v_oh4
    k "Oops, you’re right about that, Natsumi. And besides, we’ll be swimming anyway! What was I thinking? Haha!"

    show keitaro talking2 at right
    voice audio.keitaro_v_rush2
    k "Let’s just get changed and catch up with everyone!"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    scene cg black with fade
    play sound clotheschanging
    $ renpy.pause (2.0, hard=True)

    scene bg_beach_night with fade
    $ location = location_beach
    show screen location
    show screen timeline
    show screen quick_menu
    play music beachside_night loop
    play bgsound sfxloop_wavesnight loop

    show keitaro_swim at center
    show keitaro relief4 at center
    voice audio.keitaro_v_relief5a
    k "Ahh~! The evening breeze is so nice! "

    show keitaro_swim at left2
    show keitaro relief4 at left2
    with move

    show yoshinori_swim at right2
    show yoshinori talking1 at right2
    with dissolve

    voice audio.yoshinori_v_goodeve1a
    yo "Good evening, Keitaro! Aren’t you gonna join us for the swim?"

    show keitaro surprised1 at left2
    voice audio.keitaro_v_yoshinori1
    k "Oh, Scoutmaster Yoshi! I was about to. I was just enjoying the evening breeze for a minute!"
    k "It's just been really warm tonight. And I've been watching these calm waves for a while."

    show yoshinori grin1 at right2
    voice audio.yoshinori_v_agree4a
    yo "That’s exactly why I figured this was the perfect time for it. I made sure to check the tide schedule and the weather before inviting you all out."

    show keitaro laugh2 at left2
    voice audio.keitaro_v_laugh1
    k "Haha, looks like you really prepared for this, sir. As usual!"

    show yoshinori talking1 at right2
    voice audio.yoshinori_v_agree2b
    yo "Of course! Like I said a while ago, I really wanted to spend time with you boys!"
    yo "I know this might sound a little strange, but I am reminded a lot of my own experiences here from Camp Buddy by you and your friends."

    show yoshinori talking3 at right2
    voice audio.yoshinori_v_conjunction3a
    yo "I've felt something reignite in me as a scoutmaster ever since we had that talk before the sportsfest."

    show yoshinori talking1 at right2
    voice audio.yoshinori_v_gratitude2
    yo "So, I really want to make sure I thank you for that."

    show keitaro compassion3 at left2
    voice audio.keitaro_v_compassion10
    k "Ah, it’s no problem at all, sir. I was just there to help you however I could."

    show yoshinori laugh1 at right2
    voice audio.yoshinori_v_laugh1
    yo "Haha, that’s right! You’ve been one of the few people I can trust with these kinds of things. "

    show yoshinori talking1 at right2
    voice audio.yoshinori_v_conjunction4a
    yo "And speaking of, I've actually noticed that you and Natsumi have gotten much closer recently as well."

    show keitaro talking2 at left2
    voice audio.keitaro_v_oh4
    k "Oh, yes, sir. It’s been really fun hanging out with him! "

    show yoshinori talking2 at right2
    voice audio.yoshinori_v_conjunction8a
    yo "It’s honestly really surprising to see him so relaxed and simply enjoying his time with everyone. He was never like that in any of the previous terms..."
    yo "For the longest time, Natsumi has only really been focused on doing his best as a scout and always working tirelessly to impress everyone here at camp."

    show yoshinori talking4 at right2
    voice audio.yoshinori_v_thinking1
    yo "Sometimes it really concerns me why he tries so hard... but as his scoutmaster, I have to support that kind of high-achieving character not just because it's productive..."
    yo "But also because it seems to be what makes his experience here in camp complete!"

    hide keitaro_swim
    hide keitaro talking2
    show keitaro2_swim at left2
    show keitaro2 confused1 at left2
    voice audio.keitaro_v_yoshinori3
    k "O-Oh…? W-What do you mean, Scoutmaster Yoshi?"

    show yoshinori surprised1 at right2
    voice audio.yoshinori_v_panic2c
    yo "A-Ah! Don’t worry about it, Keitaro. I just blurt things out sometimes! You’re one of the few people I can talk about things like this with, after all."

    show yoshinori talking2 at right2
    yo "Not only do you have a way with words, but you’re also a great listener too – Maybe one day you could become a scoutmaster like me!"

    show yoshinori laugh1 at right2
    voice audio.yoshinori_v_laugh1
    yo "I’ll gladly pass the Camp Buddy torch to you when the time comes!"

    hide keitaro2_swim
    hide keitaro2 confused1
    show keitaro_swim at left2
    show keitaro panic2 at left2
    voice audio.keitaro_v_aah2
    k "A-Ah! I don’t think I’m capable of following in your footsteps, Scoutmaster Yoshi… But I’m really honored to hear that from you."

    hide yoshinori_swim
    hide yoshinori laugh1
    show yoshinori2_swim at right2
    show yoshinori2 excited1 at right2
    voice audio.yoshinori_v_amazed2
    yo "But I really do mean it, Keitaro! You’ve helped me sort out my frustrations before, and now you’re helping your fellow campers too!"

    show yoshinori2 compassion1 at right2
    yo "You truly are a model scout!"

    hide keitaro_swim
    hide keitaro panic2
    show keitaro_swim_blush1 at left2
    show keitaro shy4 at left2
    voice audio.keitaro_v_gratitude2
    k "Thank you, Scoutmaster Yoshi… I don’t think I deserve all this praise, though..."

    show yoshinori2 confident1 at right2
    voice audio.yoshinori_v_disagree1
    yo "Of course, you do!"
    yo "I can't just let your efforts go unnoticed when you've done so much for both Natsumi and me."

    hide yoshinori2_swim
    hide yoshinori2 confident1
    show yoshinori_swim at right2
    show yoshinori confused2 at right2
    voice audio.yoshinori_v_thinking1
    yo "Speaking of which, where is Natsumi right now, Keitaro? I'd thought he'd be with you."

    hide keitaro_swim_blush1
    hide keitaro shy4
    show keitaro_swim at left2
    show keitaro talking2 at left2
    voice audio.keitaro_v_oh4
    k "Oh, he's just by the seaside over there, trying to take in the breeze too, sir. He looked a little concerned earlier, so I decided to stick by and do the same."

    show yoshinori talking1 at right2
    voice audio.yoshinori_v_conjunction8e
    yo "Well, maybe you can fetch him for me. I'm sure a good night's swim will help clear his head of all his troubles."
    yo "I'll see you two in the water, alright? I'll just go check on Hiro and Yoichi to make sure they're not playing too rough."

    show keitaro talking1 at left2
    voice audio.keitaro_v_agree5a
    k "Alright, sir!"

    hide screen location
    hide screen timeline
    hide screen quick_menu
    $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
    $ renpy.music.stop(channel='music', fadeout = 3.0)
    scene cg black with fade
    $ renpy.pause (2.0, hard=True)

    scene bg_beach_night_tent with fade
    $ location = location_beach
    show screen location
    show screen timeline
    show screen quick_menu
    play bgsound2 bonfire loop
    play bgsound sfxloop_wavesnight loop

    show keitaro_swim at p5_1
    show keitaro surprised1 at p5_1
    show natsumi_swim2 at p5_5
    show natsumi thinking3 at p5_5
    k "{i}(Ah… There he is.){/i}"

    show keitaro_swim at left2
    show keitaro talking1 at left2
    show natsumi_swim2 at right2
    show natsumi worry1 at right2
    with move

    voice audio.keitaro_vsn3_line1
    k "Hey there, Natsumi! Aren’t you gonna join in? "

    show natsumi sad2 at right2
    voice audio.natsumi_vsn3_line1
    n "Ah, it’s alright, Keitaro. I’m not really in the mood to swim for tonight."

    show keitaro sad1 at left2
    voice audio.keitaro_vsn3_line2
    k "Oh..."

    show natsumi sad3 at right2
    n "..."

    hide keitaro_swim
    hide keitaro sad1
    show keitaro2_swim at left2
    show keitaro2 confused1 at left2
    voice audio.keitaro_vsn3_line3
    k "Are you still worried about us getting in trouble for night swimming…?"

    show natsumi sad2 at right2
    voice audio.natsumi_vsn3_line2
    n "Actually, yeah…"

    show natsumi talking2 at right2
    voice audio.natsumi_vsn3_line3
    n "…I’m kinda scared Sir Goro might see us at any moment."

    show keitaro2 confused2 at left2
    voice audio.keitaro_vsn3_line4
    k "I-Is that why you’re hiding here? "

    show natsumi compassion5 at right2
    voice audio.natsumi_vsn3_line4
    n "H-Haha… You really know how to read me, Keitaro… "

    show keitaro2 awkward1 at left2
    voice audio.keitaro_vsn3_line5
    k "Well, you can tell me what you’re thinking, and I’ll listen…"

    show natsumi awkward1 at right2
    voice audio.natsumi_vsn3_line5
    n "Ah..."

    show natsumi sad2 at right2
    voice audio.natsumi_vsn3_line6
    n "I just wonder why Scoutmaster Yoshi would break the few simple rules Sir Goro set over something like this… "

    show natsumi worry3 at right2
    voice audio.natsumi_vsn3_line7
    n "…up to the point that he made the other scoutmasters stall Sir Goro for him."

    show natsumi sad2 at right2
    voice audio.natsumi_vsn3_line8
    n "Doesn’t it bother you that Scoutmaster Yoshi is the one who always tells us to follow the rules, but decides to break them now?"

    show keitaro2 thinking2 at left2
    voice audio.keitaro_vsn3_line6
    k "Well… we’ve always followed Scoutmaster Yoshi because we know he has his reasons."

    hide keitaro2_swim
    hide keitaro2 thinking2
    show keitaro_swim at left2
    show keitaro talking2 at left2
    voice audio.keitaro_vsn3_line7
    k "I’m sure he just wants to spend time with us and show that he can have fun too… "

    show keitaro talking2 at left2
    voice audio.keitaro_vsn3_line8
    k "It’s kind of like how you hung out with us instead of doing chores, when you learned to relax a little."

    show natsumi talking2 at right2
    voice audio.natsumi_vsn3_line9
    n "I see…"

    hide keitaro_swim
    hide keitaro talking2
    show keitaro2_swim at left2
    show keitaro2 thinking2 at left2
    voice audio.keitaro_vsn3_line9
    k "But I do get why you feel that way, though... "

    show keitaro2 talking3 at left2
    voice audio.keitaro_vsn3_line10
    k "When I first joined camp, I always thought of Scoutmaster Yoshi as someone who always stuck to the rules no matter what."

    hide keitaro2_swim
    hide keitaro2 talking3
    show keitaro_swim at left2
    show keitaro talking1 at left2
    voice audio.keitaro_vsn3_line11
    k "But as the days went by, I slowly realized there was more to him than a leader we needed to follow. He was a person who had his own flaws too…"

    voice audio.keitaro_vsn3_line12
    k "And that’s perfectly fine! In fact, I respect him much more because of it!"

    show natsumi thinking1 at right2
    n "..."

    show keitaro confused1 at left2
    voice audio.keitaro_vsn3_line13
    k "Natsumi…?"

    show natsumi shy2 at right2
    voice audio.natsumi_vsn3_line10
    n "I’m so sorry, Keitaro… But I’m just so confused right now…"

    show natsumi sad2 at right2
    voice audio.natsumi_vsn3_line11
    n "I mean, over the past few days of this vacation, there were so many times I needed to readjust myself…"

    show natsumi sad5 at right2
    voice audio.natsumi_vsn3_line12
    n "I was overthinking… I was trying to follow rules too much… and now, I’m making a big deal over something so simple…"

    voice audio.natsumi_vsn3_line13
    n "I feel like I’m going in circles because there’s no way I can keep things balanced… "

    show natsumi sad3 at right2
    voice audio.natsumi_vsn3_line14
    n "And I know it’s even more frustrating for you and everyone else to have to keep telling me to relax or not overthink things…"

    voice audio.natsumi_vsn3_line15
    n "It’s really made me think about why I work this hard and why I’m so strict with myself in the first place…."

    $ shuffle_menu()
    $ working = False
    menu:
        n "It’s really made me think about why I work this hard and why I’m so strict with myself in the first place….{fast}"
        "Only you can answer that, Natsumi...":
            $ working = True
            $ score_natsumi += 2
            show keitaro talking1 at left2
            voice audio.keitaro_vsn3_line14d1
            k "Only you can answer that, Natsumi…"

            show natsumi compassion1 at right2
            voice audio.natsumi_vsn3_line16d
            n "Keitaro…"
        "You must have a reason too...":
            $ working = True
            $ score_natsumi += 1
            show keitaro talking1 at left2
            voice audio.keitaro_vsn3_line14c1
            k "I’m sure you have your reasons, Natsumi… You probably just don’t know what they are yet…"

            show natsumi awkward1 at right2
            n "..."
        "I don't know either...":
            $ working = True
            $ score_natsumi -= 1
            show keitaro sad2 at left2
            voice audio.keitaro_vsn3_line14b1
            k "I’m not sure either, Natsumi…"

            show natsumi confused2 at right2
            voice audio.natsumi_vsn3_line16b
            n "It’s something I have to figure out on my own, huh…?"
        "There's no use thinking about it even more.":
            $ working = True
            $ score_natsumi -= 1
            show keitaro worry1 at left2
            voice audio.keitaro_vsn3_line14a1
            k "I don’t think there’s any point in thinking about it, Natsumi."

            show natsumi awkward1 at right2
            n "..."

    show keitaro compassion3 at left2
    voice audio.keitaro_vsn3_line15
    k "Look. You may not have the answers now, but that doesn’t mean you’re not trying hard enough…"

    show keitaro talking1 at left2
    voice audio.keitaro_vsn3_line16
    k "Some things just take time to figure out… You shouldn’t be so hard on yourself."

    show keitaro worry1 at left2
    voice audio.keitaro_vsn3_line17
    k "What you’re feeling right now is normal… "

    show keitaro normal2 at left2
    voice audio.keitaro_vsn3_line18
    k "But I want you to realize that these moments are all a part of learning more about yourself."

    show natsumi sigh1 at right2
    voice audio.natsumi_vsn3_line17
    n "*sigh*"

    show natsumi shy2 at right2
    voice audio.natsumi_vsn3_line18
    n "I don’t know how you never get tired of dealing with me, Keitaro…"

    show natsumi compassion1 at right2
    voice audio.natsumi_vsn3_line19
    n "But, I really appreciate you listening to me and trying to give me advice…"

    show keitaro talking1 at left2
    voice audio.keitaro_vsn3_line19
    k "Of course, Natsumi. I’ll always be here for you to help you out."

    show natsumi talking1 at right2
    voice audio.natsumi_vsn3_line20
    n "And I’m sure I’ll figure it out as long as I keep trying, just like you said…"

    show keitaro talking2 at left2
    voice audio.keitaro_vsn3_line20
    k "That’s right! We just keep at it together!"

    $ renpy.pause (2.0, hard=True)

    voice audio.keitaro_v_idea1
    k "If you want, you could always take your mind off things by helping me write in my journal."

    show natsumi compassion2 at right2
    voice audio.natsumi_v_agree8c
    n "I think that’s a good idea, Keitaro."

    show keitaro grin1 at left2
    voice audio.keitaro_v_compliment1c
    k "Great! Let me just go get it from the tent really quick and we can start writing right here."

    show natsumi compassion2 at right2
    voice audio.natsumi_v_agree5a
    n "Sure thing!"


    $ preferences.afm_enable = False
    $ renpy.music.stop(channel='music', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound', fadeout = 2.0)
    $ renpy.music.stop(channel='bgsound2', fadeout = 2.0)
    hide screen location
    hide screen timeline
    hide screen quick_menu
    scene cg black with fade
    play music greatest_memories_minigame
    $ renpy.pause (2.0, hard=True)

    $ label_afterjournal = "day17natsumi_afterjournal"
    $ journal_day = 17
    jump journal_start

    label day17natsumi_afterjournal:
        $ renpy.music.stop(channel='music', fadeout = 2.0)
        scene bg_beach_night_tent with fade
        play bgsound sfxloop_wavesnight loop
        play bgsound2 bonfire loop
        show screen location
        show screen timeline
        show screen quick_menu
        show keitaro_swim at center
        show keitaro normal1 at center
        show natsumi_swim2 at right
        show natsumi normal1 at right
        with move

        show yoshinori_swim at left
        show yoshinori talking2 at left
        with dissolve

        voice audio.yoshinori_v_thereyouare1
        yo "Ah! There you are, you two!"
        yo "I was getting worried you two might’ve wandered off!"

        show keitaro talking2 at center
        voice audio.keitaro_v_oh3
        k "O-Oh, we were just enjoying the breeze, sir!"

        show yoshinori talking1 at left
        voice audio.yoshinori_v_conjunction8a
        yo "Well, the weather has gotten a bit colder, so I decided to cut our night swimming short and let you all get back to your tents before anyone catches a cold!"

        show keitaro laugh1 at center
        voice audio.keitaro_v_laugh1
        k "Haha, looks like we ended up not swimming at all, huh Natsumi?"

        show natsumi compassion2 at right
        voice audio.natsumi_v_agree8b
        n "A-Ah, yeah…"

        show yoshinori talking3 at left
        voice audio.yoshinori_v_conjunction8a
        yo "Well, you two looked like you had a relaxing time over here, at least! That’s what matters!"

        show yoshinori smile1 at left
        voice audio.yoshinori_v_gratitude2
        yo "Thanks again for letting me spend time with you, boys!"

        $ renpy.music.stop(channel='music', fadeout = 3.0)
        $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
        scene cg black with fade
        k "{i}Once everyone quietly dried off from the swim, we all headed back to our tents for a goodnight’s rest.{/i}"
        k "{i}My talk with Natsumi left him and I with a lot of things to think about…{/i}"
        k "{i}I know he’s still confused, but I just have to make sure I help him through it whenever I can…{/i}"

        hide screen location
        hide screen timeline
        hide screen quick_menu
        $ renpy.music.stop(channel='music', fadeout = 3.0)
        $ renpy.music.stop(channel='bgsound', fadeout = 3.0)
        $ renpy.music.stop(channel='bgsound2', fadeout = 2.0)
        scene cg black with fade
        play sound sleeping_time
        $ time_transition_night_to_day()

        jump day18_natsumi
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
