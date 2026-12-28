# Battle: radio (R, page count fixed), results and reminders (F), names (NM, FULL), short labels (LB, TER).
from briefings import T as TA
R={} # radio / story: page count must match the original
DROP="Leader to all units: 20 minutes to the drop point."
CLEAR="The sky over the area is clear. No enemy planes nearby."
GO="All Silver Foxes, we are entering the area now. Starting the drop countdown."
SUB1="All Silver Foxes, we have reached the launch point."
SUB2="Depth is now 50. Two minutes to launch depth."
SUB3="All units, make your final checks and board your Cargobirds. I repeat:"
SUB4="All units, get ready to launch right away."
CD1="Launch depth reached. Starting countdown. 10, 9, 8, 7"
R[0x1330dc]=[DROP,CLEAR,"Meteor Leader to Silver Fox: this is as far as we go. Good luck.",GO]
R[0x1331db]=[DROP,"Meteor Leader to drop team: no enemy planes in the area. Just follow me.",
"This is Meteor Leader. We're at the attack point. I see three targets.","From the nearest: Alpha.","Bravo.","And Charlie.","Which one do you want hit?",
"None of them. I want a fourth.","A fourth?! What are you up to?","Bomb the airfield up ahead. It'll draw the enemy's attention that way.",
"You always ask for the tough jobs. We should be getting danger pay for this.","Don't say that. It's tough for all of us.",
"Got it. We'll be your decoy. So make it a big show, for us too! Good luck!",GO]
R[0x1334e4]=["This is Meteor Leader. We've reached the target area.","We'll await orders here from 1155.",
"Sugar Bowl Leader here. We're at the drop point. Dropping the Sugar team now.","Drop complete. Sugar team can open fire from 1155.","Good luck.",
"All Silver Foxes, we are entering the area now.","Enemy status unknown. We drop with zero information.","Brace yourselves! Starting the drop countdown."]
R[0x133678]=["All Checkmates, entering the area now. We can give fire support in five minutes.","Meteor Leader here. We're out of time. Meteor squadron is heading home.",
"Eagle Leader here. We're a little late. We'll be there in five minutes."]
R[0x133764]=["Eagle Leader here. We're out of time. Eagle flight is heading home."]
R[0x1337b0]=["This is the fuel depot! Enemy units are closing in. We can't hold out much longer!","In 10 minutes we'll abandon the depot and fall back!"]
R[0x133834]=["This is the fuel depot. Our backup has arrived. We can hold this line!","DoLLS Leader, mission accomplished!"]
R[0x1338a4]=["This is the fuel depot. Our backup is now fighting the enemy vanguard. We're out of danger.","DoLLS Leader, it was close, but the mission is a success."]
R[0x133944]=["This is the fuel depot. We have abandoned the depot. I repeat: the depot is abandoned.","The mission has failed. Everyone, pull out!"]
R[0x1339e8]=[SUB1,SUB2,SUB3,SUB4,"Now, let's see how our secret weapon turned out. All aboard!",CD1,"6, 5, 4, 3, 2, 1","Here we go!","Launch successful! Boosters on!","Break point! Begin the drop!"]
R[0x133b9c]=["We found Lt. Col. Wyler!","Lt. Col. Wyler is secured! Please pull out quickly."]
R[0x133bf4]=["It's pickup time. Let's go up and wait for Silver Fox. All hands, prepare to surface!","Aquarius to Silver Fox: your shuttle bus is here."]
R[0x133c80]=["Got it. We have him. Let's go home."]
R[0x133cb4]=["This is Silver Fox. Wait! We have a problem. We don't have Lt. Col. Wyler yet.","What?!","We still haven't found him. Can you wait a bit longer?",
"But I can't put the Aquarius in danger.","You'd leave him behind?!","I'll do what I can. Just hurry."]
R[0x133dd8]=["Silver Fox, it's time. What's your status?","Bad. We still haven't found him. Please wait.","10 more minutes. That's all I can do."]
R[0x133e5c]=["Silver Fox, we surfaced 20 minutes ago. We can't wait any more. Get over here!","I know! But..."]
FAR=["Silver Fox, you're out of extra time. I'm sorry, but this is it.","Understood. Go.","Don't hold it against us, Silver Fox. We wish you luck. Over and out.",
"Aquarius to HQ: Silver Fox has failed to recover the Lt. Col.","The mission has failed. I repeat: the mission has failed..."]
R[0x133edc]=FAR; R[0x134164]=FAR
R[0x133ffc]=["This is Silver Fox. We're on our way to the pickup point.","Got it. We don't have much time. Hurry."]
R[0x134060]=["Silver Fox, it's time. What's your status?","We're all nearly there. Can't you wait?","10 more minutes. That's all I can do."]
R[0x1340e0]=["Silver Fox, we surfaced 20 minutes ago. We can't wait any more. Get over here!","Damn! And we were so close."]
R[0x134284]=["Silver Fox to Aquarius: thanks for waiting. We're pulling out now."]
R[0x134300]=["All Silver Foxes, we are almost at the drop point. Altitude is 35,000.","Drop point. Countdown! 5, 4, 3!","Enemy planes! Six of them, closing in! Start the drop! Hurry!","Go! Go! Go!"]
R[0x1343cc]=["10 minutes to target. All units, get ready to drop.","Fox Bird! Enemy planes, six of them.","Moving to intercept.","Six of them... This'll be rough.",
"Fox Leader, what do we do?","No time to go around. We push through.","Roger.","Target locked on!","Go!","All hits! The bad guys are gone.",
"Meteor to Fox Bird: all enemy planes down. You're safe for now.","All Silver Foxes, we are entering the area now.","Starting the drop countdown."]
R[0x1345ac]=["We're finally here. The hike is over. Now it's time for lunch."]
R[0x1345f8]=["Silver Fox, this is Meteor Leader. Thanks for waiting.","Meteor flight is ready to help. More of the Air Force is on its way. Just give the word.",
"Roger that. What about the enemy's fighters?","The 1st Special took their air base, so don't worry for now. Tell us what to hit."]
R[0x134728]=["Silver Fox, this is Meteor Leader. We're low on fuel, so we have to go.","Come back safe. Good luck."]
R[0x1347d8]=["Meteor Leader to all units: we'll cover you from above.","We head home at 0720.","All Angels, Angel Wing is entering the drop area now.",
"The anti-air fire looks heavy. Brace yourselves.","Sugar Bowl is at the drop point.","Dropping Sugar now.","All Silver Foxes, we have reached the target.","Begin the drop.",
"Checkbox is at the drop point.","Starting drop countdown!","This is Candy Bag. We're at the planned drop point.","After dropping Candy, Candy Bag will head home."]
R[0x1349c0]=["Meteor to all units: it's time.","Meteor is heading home. See you.","Eagle flight is here! We'll cover you from above.","We head home at 0740."]
R[0x134a50]=["Eagle flight to all units: we're almost out of gas.","Eagle is pulling out. Good luck!","Sheepdog Leader to all units: our turn at last. We'll cover you from above.","We head home at 0800."]
R[0x134b18]=["This is Sheepdog. We're out of time.","Sheepdog is heading home. Come back safe, and good luck.",
"This is Sugar. Emergency! A retreating enemy unit is digging in just south of us.","It's a bit risky here. Sugar will move away from the enemy and set up elsewhere."]
R[0x134c20]=["This is Sugar. We should be all right. We're ready to open fire.","Lightnings to Spearhead: bomb delivery! Order any time."]
R[0x134cbc]=["Lightnings to Spearhead: the vanguard of the main force is asking for air strikes.","Some fleeing enemy units are holding out. Our orders are to help you first.","It's up to Spearhead."]
R[0x134d9c]=["Lightning Leader to Spearhead: the fleeing enemy units are finished.","The main force should reach you soon.","Sorry, but we're out of bombs. Thank you for choosing us. Lightning Leader out."]
R[0x134e6c]=["Spearhead, this is Flail 1. Is the bridge still up?","Yes. As far as I can see, London Bridge isn't falling down.","...Roger. Looks like you did it. Leave the rest to us, Spearhead."]
R[0x134f68]=["All Silver Foxes, the target is in range. We'll soon rise to launch depth.","No pickup this time. We go home after launch. Depth is 20. Starting launch countdown.","Be gentle with us.","5, 4, 3, 2, 1, launch!","Boosters on! Good luck!"]
R[0x13506c]=["Drop team, five minutes to drop.","Hurry with the final checks.","We're at the drop point.","5, 4, 3, 2, 1, drop!","Good luck!"]
R[0x135120]=["All Silver Foxes, the target is in range. We'll soon rise to launch depth.","Depth is 20. Launch countdown: 5, 4, 3, 2, 1, launch!","Boosters on! Good luck!","Break point. Begin the drop!"]
R[0x135224]=["We're on. All Silver Foxes, start the landing!"]
R[0x13525c]=["Meteor Leader to Silver Fox: can you hear me?","The cavalry's here, and the Air Force too. First, we'll clean up the sky."]
R[0x1352ec]=["Silver Fox, the sky is clear. We'll support you now."]
R[0x13532c]=["All targets destroyed. Well, we did what we came to do.","Meteor Leader to Silver Fox: urgent orders from HQ.","Omni's independent government and Earth's army have just declared a cease-fire.",
"I repeat: we have a cease-fire with Earth's expeditionary army.","Silver Fox and all planes in the air, stop fighting at once.","That's all... Everyone... The war is over..."]
R[0x13549c]=[SUB1,SUB2,SUB3,SUB4,"It's nearly time. This really is the last one. Come home alive, all of you.","Don't worry. We'll all come home alive, I'm sure of it.",
"Our high survival rate is what we're known for, after all. Besides...","Defeat just doesn't suit the DoLLS, goddesses of the battlefield.","Goddesses, huh? That's a pretty big claim.",
"Oh? I don't think so.","I agree. And so, to live up to that name... Right, Major Yao?","Yes. We are going to win this battle, no matter what! Give it all you've got, everyone!",
CD1,"6, 5, 4, 3, 2, 1","Here we go!","Launch successful! Boosters on!","Break point! Begin the drop!"]
R[0x1357f0]=["First bomb removed. Now we know how many there are: six in all.","They're all set to blow at exactly 17:00.","If even one goes off, it's over. Find them, whatever it takes."]
R[0x1358a4]=["That's three. Halfway there. Hurry!"]
R[0x1358cc]=["One left!"]
R[0x1358e0]=["30 minutes left. Haven't you found them yet?"]
R[0x135910]=["Under 15 minutes! Forget the enemy and focus on the search!"]
R[0x135948]=["5 minutes left! Don't give up yet!"]
R[0x1359a0]=["This is only training, but the enemy acts like the real thing. Be careful."]
R[0x1359f4]=["The enemy may have grenades too. Keep at least two units of space between you."]
R[0x135a54]=["Next to an enemy, you can fight hand to hand with your stun knuckle.","It hits hard, but it's risky for you too. Think before you use it."]
R[0x135aec]=["In some missions, you can call in support aircraft during battle.","But time and bomb loads are limited, so you can't always use them.","Check the status as you go."]
R[0x135ba0]=[DROP,CLEAR,GO]
# --- results and mission reminders: free page count, repacked through pointers
F={
0x12f990:"The dam burst and flooded the Miskatonic River, splitting the enemy units that were closing in on us. They lost their chance to attack and had to change their plans. Our front line is strong once more.",
0x12fa77:"Thanks to your resistance, the enemy gave up on advancing through this point. We are now chasing their fleeing units, and our front line will soon be back where it was.",
0x12fb20:"Thanks to your efforts, the secrets of Operation Rewind are safe. Your courage in this very difficult mission will be highly praised. The success of Operation Rewind, which starts soon, will be the proof of it.",
0x12fbea:"The enemy's front line had fought on, hoping for a large delivery of supplies. The news that it will never come has broken their morale, and they are running everywhere. Operation Rewind is about to succeed far beyond its first goals.",
0x12fcc1:"After this attack, the enemy command has decided to give up Hogan Valley and is pulling its front line far back. Along with the 1st Special's capture of the air base, this has proved how good our mobile infantry is. This is truly good news.",
0x12fd91:"Thanks to you, our invasion force crossed Kowloon Bridge safely. Sadly, Operation Grand Spear is ending without real success. Even so, we have left the enemy no choice but to go on the defensive.",
0x12fe8b:"Good work, everyone. After this mission, the enemy has as good as lost the power that runs its industry. Get plenty of rest until your next orders.",
0x12ff0d:"We no longer need to fear the enemy's new weapons, and they have lost the power for their industry. The morale of Earth's army must have hit bottom by now. I would like them to surrender, if possible. But Earth keeps sending endless soldiers and supplies. How long will our fight go on?",
0x130042:"Well done. Thanks to your efforts, Earth's army has lost its revival facilities, and with them the means to wake the people arriving over the next year. Admiral Hamilton of the Earth government has accepted Omni's call for a cease-fire. Here the Omni War of Independence comes to an end.",
0x13012b:"Thanks to you, the meltdown was prevented. With this, our fight is over. But even now, hundreds of thousands of people and soldiers are on their way from Earth to this planet. It will not be long before our fight is called the First Omni War of Independence. In this war, you, the DoLLS, bravely took on every mission and reached many difficult goals. You played no small part in Omni's victory. For now, let us simply pray that the peace you won for this planet will last, even one day longer. Glory to the DoLLS! And may this planet find peace...",
0x13033f:"This ends the exercise. Check your gear and pull out!",
}
def head(name,plan,goal): return f"Mission: {name}"+(f"\nPlan: {plan}" if plan else "")+f"\nGoal: {goal}"
ST="You can check your progress with [Status]."
dam="|Plant three TX48 high explosives on the dam. Each one takes 10 minutes to plant.|At each site you must carry out the planting action twice."
F[0x130362]=head("A Dam Too Far","A","Destroy Haikaram Dam")+dam; F[0x130439]=head("A Dam Too Far","B","Destroy Haikaram Dam")+dam
F[0x130510]=TA[0x5c041].replace("Outline: ","")
for o,p,t in((0x13064d,"A",1450),(0x130758,"B",1500),(0x130863,"C",1510),(0x13096e,"D",1520)):
    F[o]=head("Kidnap",p,"Recover Lt. Col. Wyler")+f"|Rescue Lt. Col. Wyler from the prison camp in the northwest of the area.|The submarine Aquarius will surface at {t} to pick you up.|By then, everyone must be south of the road on the southern delta."
for o,p in((0x130a79,"A"),(0x130b3a,"B")): F[o]=head("Overkill",p,"Wipe out the transports")+"|Destroy at least 80% of the enemy's trucks, then escape to the northern mountains.|"+ST
F[0x130bfb]='|'.join(TA[0x5c3e7].replace("Outline: ","").split('|')[:4])
for o,p in((0x130d13,"A"),(0x130eb2,"B")): F[o]=head("Spearhead",p,"Save Kowloon Bridge")+"|"+'|'.join(TA[0x5c563].split('|')[2:5])
for o,p in((0x131051,"A"),(0x131151,"B")): F[o]=head("Atomic Buster",p,"Destroy the transports")+"|"+'|'.join(TA[0x5c746].replace("Outline: ","").split('|')[1:3])
F[0x131251]='|'.join(TA[0x5c8c3].replace("Outline: ","").split('|')[:4])
F[0x131374]=TA[0x5ca52].replace("Outline: ",""); F[0x131462]=TA[0x5cb46].replace("Outline: ","")
F[0x131598]="Mission: Training\nGoal: Destroy all enemies|Destroy every enemy unit that enters from point D-57.|They have less than one platoon, so this should be a fairly easy mission."
M=["A Dam Too Far","Niagara Drop","Kidnap","Overkill","Mountain Hike","Spearhead","Atomic Buster","Omni Syndrome","Power Dolls","Last Moment","Training"]
L=(0x131734,0x131778,0x1317bc,0x1317fe,0x131840,0x131882,0x1318c6,0x13190a,0x13194e,0x13198e); V=(0x1319ec,0x131a30,0x131a74,0x131ab6,0x131af8,0x131b3a,0x131b7e,0x131bc2,0x131c06,0x131c46)
for tab,q in((L,"Load it?"),(V,"Save over it?")):
    for i,o in enumerate(tab): F[o]=f"Scenario {i+1} save:\n{M[i]}\n{q}\n\0"
F[0x1319d2]="No data to load\n\0"; F[0x131c8a]="No save data\nSave here?\n\0"
# --- names: repacked through pointers. k=8x12 one-byte text, else narrow
NM=["Hardy","Yao","Julia","Selma","Fan","Alice","Newland","Feilun","Reiburg","Schere","Quanmei","Knox",
"Marine Lt. Col.","Navy Lt. Cmdr.","Army Captain","Navy Ensign","Marine Captain","Air Def. 1st Lt",
"Armored Infantry","Armored Support","Armored Assault","Armored Infantry","Armored Assault","Armored Infantry",
"M58T Main Tank","M21B Troop Carrier","M43T Medium Tank","M1SC Scout Car","M150 Trailer","M3AA Anti-Air Gun","M3ML Missile Car",
"TS2A Armored Inf.","TS2B Armored Inf.","TSR1 Armored Inf.","TS2C Armored Inf.","TS3C Armored Inf.","TS3 Armored Inf."]
FULL=["Hardy Newland","Yao Feilun","Julia Reiburg","Selma Schere","Fan Quanmei","Alice Knox"]
# --- fixed-size labels {offset: (original, english)}
LB=[(0x9cba0,"全体図","Map"),(0x9cba7,"部隊一覧","Units"),(0x9cb3a,"オムニ軍行動フェイズ","Omni Army's Turn"),(0x9cb4f,"移動できません","Cannot move"),(0x9cb5e,"移　動","Move"),(0x9cb65,"武　装","Attack"),(0x9cb6c,"デ－タ","Data"),(0x9cb73,"特　殊","Action"),
(0x9cb7a,"攻撃範囲外です","Out of range"),(0x9cb89,"攻撃範囲に敵はいません","No enemy in range"),(0x9cbb0,"行動終了","End Move"),(0x9cbb9,"システム","System"),(0x9cbc2,"武　装","Attack"),(0x9cbc9,"特　殊","Action"),(0x9cbd0,"終　了","End"),
(0x9cbd7,"攻撃範囲外です","Out of range"),(0x9cbe6,"攻撃範囲に敵はいません","No enemy in range"),(0x9cc13,"セ－ブ　","Save"),(0x9cc1c,"ロ－ド　","Load"),(0x9cc25,"環境設定","Options"),(0x9cc2e,"撤　退　","Retreat"),
(0x9cc61,"アニメ　","Animate"),(0x9cc6a,"グリッド","Grid"),(0x9cc73,"アニメをＯＦＦにします","Turn animation off?"),(0x9cc8a,"アニメをＯＮにします","Turn animation on?"),(0x9cc9f,"グリッドをＯＦＦにします","Turn the grid off?"),(0x9ccb8,"グリッドをＯＮにします","Turn the grid on?"),
(0x9cccf,"実　行","OK"),(0x9ccd6,"中　断","Cancel"),(0x9ccf2,"実　行","OK"),(0x9ccf9,"中　断","Cancel"),(0x9cd00,"実　行","OK"),(0x9cd07,"中　断","Cancel"),(0x9cd0e,"プラン内容","Plan Info"),(0x9cd19,"ＥＸＩＴ","Exit"),
(0x9cd22,"爆弾設置","Set Bomb"),(0x9cd34,"捕虜捜索","Search"),(0x9cd3d,"爆弾設置","Set Bomb"),(0x9cd46,"装置破壊","Sabotage"),(0x9cd4f,"爆弾排除","Defuse"),(0x9cd58,"状況確認","Status"),(0x9cd61,"支援要請","Support"),
(0x9cd6a,"支援地域を選択してください","Choose the support area"),(0x9cd85,"　　　爆弾設置終了","   Bomb planted"),(0x9cd98,"　　　爆弾設置中","   Planting..."),(0x9cda9,"　　　爆弾設置終了","   Bomb planted"),(0x9cdbc,"　　　爆弾設置中","   Planting..."),
(0x9cdcd,"安全装置破壊","Sabotaging.."),(0x9cdda,"装置は破壊しています","Already destroyed"),(0x9cdef,"爆弾発見　排除します","Bomb! Removing it."),(0x9ce04,"爆弾は排除しました","Bomb removed"),
(0x9ce17,"中佐はいませんでした","He is not here"),(0x9ce2c,"中佐はいませんでした","He is not here"),(0x9ce41,"ワイラー中佐を救出","Wyler rescued!"),(0x9ce54,"ワイラー中佐は救出ずみ","Wyler is already safe"),
(0x9ce6b,"作戦エリアから撤退します","Retreat from the area?"),(0x9ce84,"作戦エリアから撤退します","Retreat from the area?"),(0x9ce9d,"範囲外です","Too far"),(0x9cea8,"その地点に味方はいません","No ally at that point"),(0x9cec1,"補給物資がありません","No supplies left"),
(0x9ced6,"実　行","OK"),(0x9cedd,"中　断","Cancel"),(0x9cee4,"攻撃範囲に敵はいません","No enemy in range"),
(0x8cc48,"移　動","Move"),(0xa2512,"政府軍行動フェイズ","Earth Army's Turn"),(0xa2525,"爆弾を設置中","Planting..."),(0xa2532,"爆弾を設置完了","Bomb planted"),
(0xb03fe,"３箇所の爆薬設置箇所の内、","Of the 3 bomb sites,"),(0xb0419,"どこにも設置出来ていません。","none are planted yet."),(0xb0436,"１箇所設置出来ています。","1 is planted."),(0xb044f,"２箇所設置出来ています。","2 are planted."),(0xb0468,"３箇所設置出来ています。","all 3 are planted."),
(0xb0481,"現在？ユニットが侵入しています。","Now ？ units have got through."),(0xb04a2,"ワイラー中佐、未救出！","Wyler not rescued yet!"),(0xb04b9,"ワイラー中佐、救出完了！","Wyler rescued!"),
(0xb04d2,"現在の破壊率は？０％です。","Destroyed now:？0%"),(0xb04ed,"現在の破壊率は１００％です。","Destroyed now: 100%"),(0xb050a,"現在、　？分占拠しています。","Held: 　？ of 30 minutes"),
(0xb0527,"４箇所の爆薬設置箇所の内、","Of the 4 bomb sites,"),(0xb0542,"？箇所に設置されています。","？ have enemy bombs."),(0xb055d,"トレーラーをすべて破壊！","All trailers destroyed!"),
(0xb0577,"現在？台のトレーラーを破壊して","Now ？ trailers destroyed"),(0xb0596,"います。","so far."),(0xb059f,"４箇所の爆薬設置箇所の内？箇所","Bomb sites done so far: ？"),(0xb05be,"に設置されています。","out of 4."),
(0xb05d3,"１２箇所の安全装置の内　？箇所","Devices broken so far:　？"),(0xb05f2,"破壊出来ています。","out of 12."),(0xb0605,"６箇所の爆薬設置箇所の内？箇所","Bombs removed so far:   ？"),(0xb0624,"排除されています。","out of 6."),(0xb0637,"トレーニング中です","Training"),
]
TER="Flat 1,Road 1,Forest 2,River 2,Cliff 2,Rough 2,Bridge 1,Base 1,No go,No go,Dam 1,No go,No go,No go,No go,No go,No go".split(',')
ANK=[(0x12f83a,"REPAIR KIT   -- -- --")]
