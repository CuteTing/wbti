# WBTI 人格头像 — NanoBanana 生成提示词

## 总体说明
- 36个人格角色，排列为 **6行 × 6列** 网格
- 风格：**扁平化线条插画 + 轻微马赛克/像素风**（flat design line art with subtle mosaic pixel texture）
- 每个角色全身像，Q版比例（大头小身，约2.5头身）
- **白色纯净背景**（方便后期抠图）
- 每个角色有独特的代表色系服装 + 标志性道具
- 角色之间保持均匀间距，无重叠
- **严格禁止任何文字、字母、数字、标签出现在画面中**

---

## 英文主提示词（推荐）

```
A 6x6 grid sprite sheet of 36 unique full-body character illustrations. Art style: flat design vector line art with subtle mosaic pixel texture, clean black outlines, solid color fills with minimal shading, slightly blocky pixelated edges giving a retro mosaic feel. Characters have chibi proportions (large head, small body, 2.5 head-to-body ratio). Pure white background, no shadows, no ground plane. Equal spacing in a uniform grid. ABSOLUTELY NO TEXT, NO LETTERS, NO NUMBERS, NO LABELS, NO WORDS ANYWHERE IN THE IMAGE.

Each character is a distinct office worker personality with unique color palette, outfit, pose, and one signature prop. Style must be perfectly consistent across all 36 characters.

Row 1, left to right:
1. Overworked warrior — red-orange suit, messy hair, dark eye circles, holding laptop and coffee cup, small flame icons above head
2. Slacker — teal-blue hoodie, slouching pose, hiding phone behind a folder, sly grin, half-closed eyes, tiny fish icon nearby
3. Presentation master — navy blazer with orange pocket square, confident pointing pose, laser pointer in hand, rectangular glasses
4. Helper — gray-blue utility vest with many pockets, carrying toolbox and wrench and clipboard simultaneously, tired smile
5. Yes-man — beige shirt with tie, stiff robotic standing pose, holding rubber stamp, blank obedient face
6. Quitter — light green windbreaker, sneakers, backpack on shoulder, running mid-stride, looking back with grin, paper in hand

Row 2, left to right:
7. Wannabe boss — purple suit with gold clip, arms crossed power pose, tiny floating crown above head, stern junior face
8. Caffeine addict — warm brown cardigan, lovingly hugging a giant coffee mug, more cups at feet, blissful closed eyes
9. Silent one — dark gray turtleneck, finger on lips shushing gesture, wearing headphones, mute icon floating nearby
10. Humble-bragger — lavender purple outfit with gold accessories, hair flip pose, holding shopping bags, winking smirk
11. Mentally checked out — faded blue-gray shirt with loose tie, chin on hand daydreaming pose, tiny palm tree thought bubble
12. Justice warrior — red power jacket, standing firmly hands on hips, holding a thick book, stern determined expression

Row 3, left to right:
13. Salted fish — pale cyan washed-out clothes, lying flat reclining pose, half-closed eyes, cartoon fish shape in design
14. Meeting addict — charcoal suit, surrounded by floating calendar icons, holding tablet with packed schedule, frazzled look
15. Scapegoat — dark olive green clothes, carrying a huge black wok/pot on back, bent forward, weary resigned face
16. Networker — bright coral-orange blazer, wide open welcoming arms, scattered business cards around, huge smile
17. Clock-watcher — mint green business casual, one foot stepping toward exit, prominent wristwatch, satisfied smile
18. Competitive eagle — dark gold military jacket, sharp forward-leaning pose, pointer stick in hand, fierce hawk-like eyes

Row 4, left to right:
19. Remote worker — teal-cyan tech wear, signal wave icon on chest, laptop under arm, standing on globe icon, calm focus
20. Daydreamer — sky blue shirt, chin on hand thinking pose, thought bubbles with coin icons and island above head
21. Work devotee — steel blue jumpsuit, salute-like firm stance, holding hammer high, determined eyes, sweat drops
22. Gossip — warm rose-pink cardigan, leaning forward whispering with hand cupping mouth, teacup in other hand, sly smile
23. Complainer — yellow-orange hoodie with rolled sleeves, one hand pointing accusingly, other on keyboard, angry productive face
24. Professional — clean navy suit perfectly pressed, standing tall with folder and pen, badge on chest, composed confidence

Row 5, left to right:
25. AI worker — white-silver futuristic outfit with circuit line patterns, small floating robot hologram beside, chin on hand, cool smile
26. Manipulated worker — pale lilac purple, hunched shoulders, head down wilting posture, small dark cloud above, sad puppy eyes
27. Jargon master — sharp teal suit with geometric patterns, holding marker and ruler, enthusiastic presenter pointing pose
28. Invisible worker — semi-translucent ghostly pale outfit, fading limbs effect, one hand waving goodbye, mysterious half-smile
29. Blame deflector — bright yellow safety vest, dynamic dodging pose pushing something away, flying pan passing by, nimble smirk
30. Deadline chaser — bright red outfit with bell accessories, urgently pointing at wrist, holding megaphone, intense wide eyes

Row 6, left to right:
31. Corner creature — forest green hoodie with leaf motifs, curled-up sitting pose, small plants on shoulders, peaceful content smile
32. Job hopper — electric blue activewear, jumping mid-air between two platforms, briefcase with papers flying out, excited face
33. Clock-in perfectionist — orange-yellow uniform, military precision stance, punching a time clock machine, laser focused eyes
34. Team-building phobic — soft gray muted outfit, peeking from behind a potted plant, holding a paper form, anxious sweating
35. Bright-eyed newbie — fresh spring green suit looking brand-new, eager attention stance, notebook and pen, sparkling star eyes
36. Unclassifiable laugher — rainbow multicolored patchwork outfit, arms spread wide laughing, floating question marks, eyes shut laughing

CRITICAL RULES:
- ZERO text anywhere. No letters, numbers, labels, captions, watermarks, or any written characters in the entire image.
- Pure white background only. No colored backgrounds per cell.
- Flat line art style with clean black outlines, solid fills, subtle blocky mosaic pixel texture on edges.
- All 36 characters in one image, 6 rows x 6 columns, evenly spaced.
- Consistent proportions and style across every character.
- Minimum resolution 4096x4096 pixels.
```

---

## 中文分批提示词（如需拆行生成）

### 通用前缀（每批开头都加这段）
```
扁平化矢量线条插画风格，带轻微马赛克像素纹理，干净黑色描边，纯色填充，极简阴影。一排6个全身Q版办公室角色，纯白背景，等距排列。画面中不允许出现任何文字、字母、数字、标签。从左到右：
```

### 批次1: Row 1
```
扁平化矢量线条插画风格，带轻微马赛克像素纹理，干净黑色描边，纯色填充，极简阴影。一排6个全身Q版办公室角色，纯白背景，等距排列。画面中不允许出现任何文字、字母、数字、标签。从左到右：
1.红橙西装，蓬乱头发黑眼圈，一手抱笔记本一手端咖啡，头顶小火焰图标
2.青蓝色卫衣，懒散靠姿，文件夹后偷看手机，贼笑表情，旁边漂浮小鱼图标
3.藏青西装橙色口袋巾，自信指向前方姿势，手持激光笔，方框眼镜
4.灰蓝工装马甲多口袋，同时拿着工具箱扳手和文件板，疲惫但微笑
5.米色衬衫领带，僵直站姿如机器人，一手持橡皮章，面无表情
6.浅绿冲锋衣运动鞋双肩包，奔跑姿势回头笑，手中挥着一张纸
```

### 批次2: Row 2
```
扁平化矢量线条插画风格，带轻微马赛克像素纹理，干净黑色描边，纯色填充，极简阴影。一排6个全身Q版办公室角色，纯白背景，等距排列。画面中不允许出现任何文字、字母、数字、标签。从左到右：
1.紫色西装金色领带夹，双臂交叉权力姿势，头顶悬浮小皇冠图标
2.暖棕色开衫，深情拥抱巨型咖啡杯，脚边散落多个小杯子，闭眼享受
3.深灰高领毛衣，手指放嘴唇嘘声手势，戴耳机，旁边悬浮静音图标
4.薰衣草紫配金色配饰，随性撩发姿势，提购物袋，单眼眨眼
5.褪色蓝灰衬衫松开的领带，托腮发呆远望，头顶漂浮椰子树泡泡
6.红色西装外套，叉腰站姿，手持一本厚书，严肃正义表情
```

### 批次3: Row 3
```
扁平化矢量线条插画风格，带轻微马赛克像素纹理，干净黑色描边，纯色填充，极简阴影。一排6个全身Q版办公室角色，纯白背景，等距排列。画面中不允许出现任何文字、字母、数字、标签。从左到右：
1.浅青色洗白休闲装，瘫躺斜靠姿势，半闭眼完全放松，身体融入鱼形轮廓
2.炭灰西装，被悬浮日历图标包围，手持一个排满日程的平板，略焦虑表情
3.暗橄榄绿服装，背上扛着巨大黑色铁锅，弯腰负重，无奈疲惫面容
4.亮珊瑚橙西装，张开双臂欢迎姿势，周围散落小卡片，灿烂大笑
5.薄荷绿商务休闲装，一脚迈向画面外侧，手腕上大表盘，满足微笑
6.暗金琥珀军装风夹克，鹰爪般锐利前倾姿势，手持教鞭，锐利鹰眼
```

### 批次4: Row 4
```
扁平化矢量线条插画风格，带轻微马赛克像素纹理，干净黑色描边，纯色填充，极简阴影。一排6个全身Q版办公室角色，纯白背景，等距排列。画面中不允许出现任何文字、字母、数字、标签。从左到右：
1.青蓝科技风穿搭，胸口信号波图标，一手夹笔记本站在地球图标上
2.天蓝衬衫，托腮思考姿势，头顶泡泡里有硬币和小岛图标，做梦表情
3.钢蓝色工装连体服，敬礼般坚定站姿高举锤子，眼神坚定额头汗珠
4.暖玫瑰粉开衫，前倾捂嘴悄悄话姿势，另一手端茶杯，促狭微笑
5.黄橙色卫衣卷起袖子，一手指前方另一手敲键盘，头顶感叹号泡泡，怒脸
6.干净藏青西装笔挺，挺拔站姿持文档和笔，胸前圆形徽章，沉稳表情
```

### 批次5: Row 5
```
扁平化矢量线条插画风格，带轻微马赛克像素纹理，干净黑色描边，纯色填充，极简阴影。一排6个全身Q版办公室角色，纯白背景，等距排列。画面中不允许出现任何文字、字母、数字、标签。从左到右：
1.银白未来风电路纹路服装，旁边悬浮小机器人全息影像，托腮审视，酷酷微笑
2.浅丁香紫服装，耸肩弯腰低头姿势，头顶小乌云图标，不安狗狗眼搓手
3.锐利青绿西装几何图案，持白板笔和直尺，单手指向前方，激情演讲姿势
4.半透明苍白幽灵感服装，四肢渐隐效果，一手举起挥手告别，神秘半笑
5.亮黄安全背心，闪避推开格挡姿势，一口飞来的炒锅从身旁掠过，灵活得意
6.亮红色服装附铃铛配饰，一手急切指表另一手持喇叭，焦急瞪大眼前倾
```

### 批次6: Row 6
```
扁平化矢量线条插画风格，带轻微马赛克像素纹理，干净黑色描边，纯色填充，极简阴影。一排6个全身Q版办公室角色，纯白背景，等距排列。画面中不允许出现任何文字、字母、数字、标签。从左到右：
1.森林绿帽衫叶子图案，蜷缩坐姿，肩上长出小植物，安静满足微笑
2.电光蓝运动风，两个平台间跳跃腾空姿势，手提公文包纸张飞出，兴奋表情
3.橙黄色制服军事精准站姿，一手拍打打卡机，手腕大表盘，激光聚焦眼神
4.柔灰低调服装，躲在盆栽后面探头姿势，手握一张纸，焦虑冒汗
5.清新嫩绿西装崭新感，立正渴望姿势，手持笔记本和笔，眼冒星星纯真兴奋
6.彩虹色拼接服装，张开双臂大笑姿势，周围漂浮问号图标，笑到眯眼
```

---

## 生成后处理
生成完成后，使用 `scripts/split_avatars.py` 脚本将大图切割为单独头像。
脚本自动裁剪每个单元格的角色区域，移除白色背景、裁剪透明边距，输出 512×512 透明 WebP。
