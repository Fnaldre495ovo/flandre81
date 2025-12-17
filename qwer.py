import streamlit as st
from PIL import Image
import io
import pandas as pd

# 全局页面配置（需放在最顶部）
st.set_page_config(
    page_title="综合功能网站",
    page_icon="🌟",
    layout="wide"
)

# 侧边栏 - 功能模块选择
st.sidebar.title("功能导航")
selected_module = st.sidebar.selectbox(
    "选择功能模块",
    [
        "虚空女皇·卑尔维斯",
        "我的相册",
        "简易音乐播放器",
        "个人简历生成器",
        "无敌少侠视频播放"
    ]
)

# ========== 1. 虚空女皇·卑尔维斯模块 ==========
if selected_module == "虚空女皇·卑尔维斯":
    # 设置页面主标题，添加🦇emoji增强视觉效果
    st.title("🦇虚空女皇·卑尔维斯🦇")
    # 显示纯文本内容，标注英雄的英文名称
    st.text("The Empress of the Void Bel'Veth")
    # 渲染markdown分隔线（***），用于页面内容分区，提升可读性
    st.markdown('***')

    # 设置一级子标题，标注“人物介绍”板块
    st.header("🦇人物介绍🦇")
    # 设置二级子标题，说明英雄的所属游戏背景
    st.subheader("MOBA竞技网游《英雄联盟》中的英雄角色")
    # 显示英雄详细介绍文本，包含登场信息、背景故事、技能和形态效果
    st.text("虚空女皇·卑尔维斯，是MOBA竞技网游《英雄联盟》中第160位登场的英雄角色，角色配音为Anoush NeVart， 推荐位置为打野，于12.11版本登场。卑尔维斯是一位宛如噩梦般冷酷无情的异形女王。黑暗的“虚空”吞噬了一座城市，以其作为材料创造了她。卑尔维斯的自我意识不断成长，饥渴地寻觅着各种人类的经验与情感，所到之处，无不是她的食粮。她渴望将虚空的意志贯彻到底——缓缓地将符文之地吞噬殆尽，将其转化为另一个扭曲、畸形的虚空。 [17]虚空女皇具备溶烛化紫、虚空激流、上觐沉渊、搠面皇锋、万载豪筵等技能，当其激活真身形态时，各项属性如最大生命值、非战斗状态下的移动速度、攻击距离以及整体攻击速度均会有所增强，同时，虚空激流技能还能赋予其穿墙能力。")
    # 再次渲染分隔线，分隔人物介绍和后续内容
    st.markdown('***')

    # 空的二级子标题（占位作用，可根据需要补充内容）
    st.subheader("")
    # 定义一段Python代码字符串，示例展示打印英雄名称的函数
    python_code = '''def kill():
        print("🦇虚空女皇·卑尔维斯🦇")
    '''
    # 渲染代码块，语法高亮显示Python代码，提升代码展示效果
    st.code(python_code)
    # 渲染分隔线，分隔代码块和数值板块
    st.markdown('***')

    # 设置二级子标题，标注“详细数值”板块
    st.subheader('🫯详细数值🫯')
    # 显示单指标卡片：基础属性攻击力，value为数值，delta显示变化率（10%）
    st.metric(label="基础属性攻击力", value="60 ", delta="10%")
    # 创建4列布局（等分宽度），用于并列展示多个指标
    c1, c2, c3, c4 = st.columns(4)
    # 第一列卡片：成长属性，delta为负增长（-1.5%）
    c1.metric(label="成长", value="2", delta="-1.5%")
    # 第二列卡片：护甲属性，delta为正增长（4.7%）
    c2.metric(label="护甲", value="32", delta="4.7%")
    # 第三列卡片：魔抗属性，delta为正增长（2.05%）
    c3.metric(label="魔抗", value="32", delta="2.05%")
    # 第四列卡片：生命值属性，delta_color="off"关闭delta颜色标识（默认红/绿区分正负）
    c4.metric(label="生命值", value="620", delta="105", delta_color="off")

    # 渲染分隔线，分隔数值板块和胜率板块
    st.markdown('***')
    # 设置一级子标题，标注“赛区胜率”板块
    st.header('🆚赛区胜率🆚')

    # 定义字典格式的胜率数据，key为赛区，value为对应各赛季胜率列表
    data = {
        'LPL胜率%':[22, 40, 35, 28],  # LPL赛区各赛季胜率
        'LCK胜率%':[20, 47, 68, 24],  # LCK赛区各赛季胜率
        'LMS胜率%':[16, 32, 36, 29],  # LMS赛区各赛季胜率
    }
    # 定义Series作为数据框的索引，命名为“赛季”，标注各行对应的赛季
    index = pd.Series(['第一赛季', '第二赛季', '第三赛季', '第四赛季'], name='赛季')
    # 根据数据和索引创建pandas数据框（DataFrame），结构化展示胜率数据
    df = pd.DataFrame(data, index=index)
    # 在Streamlit中渲染数据框，自动生成表格展示
    st.write(df)

    # 渲染红色文本“敬请期待”，使用markdown的颜色语法（Streamlit支持部分markdown扩展）
    st.markdown(':red[敬请期待]')

# ========== 2. 我的相册模块 ==========
elif selected_module == "我的相册":
    st.title("我的相册")

    # 1. 修正：补充 not in 关键字，初始化session_state
    if 'ind' not in st.session_state:
        st.session_state['ind'] = 0

    # 2. 修正：补充数组闭合符 ]
    # 图片数组
    images = [
        {
            'url':"https://ts1.tc.mm.bing.net/th/id/R-C.e7588db8cf1d3592f05c59354c7d7f34?rik=rVGbZ1IKYj3dSg&riu=http%3a%2f%2fseopic.699pic.com%2fphoto%2f50073%2f0161.jpg_wh1200.jpg&ehk=ugyPJtY83rc68SfHXsUbzdSMvslDJR7BzyoTGXDUPew%3d&risl=&pid=ImgRaw&r=0",
            'text':'花',
        },
        {
            'url':"https://ts1.tc.mm.bing.net/th/id/R-C.987f582c510be58755c4933cda68d525?rik=C0D21hJDYvXosw&riu=http%3a%2f%2fimg.pconline.com.cn%2fimages%2fupload%2fupc%2ftx%2fwallpaper%2f1305%2f16%2fc4%2f20990657_1368686545122.jpg&ehk=netN2qzcCVS4ALUQfDOwxAwFcy41oxC%2b0xTFvOYy5ds%3d&risl=&pid=ImgRaw&r=0",
            'text':'花海',
        },
        {
            'url':"https://ts1.tc.mm.bing.net/th/id/R-C.f5ae2e9a9976bee71d118dd402d80658?rik=nJChOY5iJSFRhQ&riu=http%3a%2f%2fimg3.redocn.com%2f20140308%2fRedocn_2014030311195180.jpg&ehk=9QqSiDRFgnBUaxV3u38ZMjQcWmYatan1pQzsCfbLFao%3d&risl=&pid=ImgRaw&r=0",
            'text':'红花',
        }
    ]  # 修正：补充数组闭合

    # 3. 修正：拼写错误 image → images
    st.image(images[st.session_state['ind']]['url'],
             caption=images[st.session_state['ind']]['text'],
             use_column_width=True)  # 加个自适应宽度更美观

    # 4. 修正：拆分上一张/下一张逻辑，修复取模运算
    def nextImg():
        # 下一张：当前索引+1，超过长度则回到0
        st.session_state['ind'] = (st.session_state['ind'] + 1) % len(images)

    def prevImg():
        # 上一张：当前索引-1，小于0则回到最后一张
        st.session_state['ind'] = (st.session_state['ind'] - 1) % len(images)

    # 5. 修正：on_click+nextImg → on_click=nextImg（赋值而非加法）
    c1, c2 = st.columns(2)

    with c1:
        st.button("上一张", on_click=prevImg, use_container_width=True)

    with c2:
        st.button("下一张", on_click=nextImg, use_container_width=True)

# ========== 3. 简易音乐播放器模块 ==========
elif selected_module == "简易音乐播放器":
    # 页面基础配置：标题+自定义图标
    st.title("简易音乐播放器")

    # 初始化会话状态：保存当前播放歌曲的索引（首次打开默认第1首）
    if 'ind' not in st.session_state:
        st.session_state['ind'] = 0

    # 音乐+封面数组：每个条目包含封面URL、歌曲名、音频URL（一一对应）
    music_list = [  # 重命名为music_list更贴合功能，原images命名不够准确
        {
            'cover_url':"http://p2.music.126.net/gse6x81HSUvPR83H1ACI_A==/5990139348552924.jpg?param=130y130",
            'song_name':'1965',
            'audio_url':'https://music.163.com/song/media/outer/url?id=5257138.mp3'
        },
        {
            'cover_url':"http://p2.music.126.net/XMvz3wqB6ZD3EEB6Ua4N7Q==/109951171491843479.jpg?param=130y130",
            'song_name':'我是愤怒',
            'audio_url':'https://music.163.com/song/media/outer/url?id=188918.mp3'
        },
        {
            'cover_url':"http://p1.music.126.net/gzY480I8iog5p0RnuYjV2Q==/109951165611278716.jpg?param=130y130",
            'song_name':'天涯',
            'audio_url':'https://music.163.com/song/media/outer/url?id=1425488080.mp3'
        }
    ]

    # 显示当前索引对应的歌曲封面
    st.image(
        music_list[st.session_state['ind']]['cover_url'],  # 当前索引的封面
        caption=music_list[st.session_state['ind']]['song_name'],  # 当前索引的歌曲名
        use_column_width=True
    )

    # 下一首函数：索引+1，超出总数则回到第1首（循环）
    def next_song():
        st.session_state['ind'] = (st.session_state['ind'] + 1) % len(music_list)

    # 上一首函数：索引-1，小于0则回到最后1首（循环）
    def prev_song():
        st.session_state['ind'] = (st.session_state['ind'] - 1) % len(music_list)

    # 创建两列布局，放置切歌按钮
    c1, c2 = st.columns(2)

    with c1:
        st.button("上一首", on_click=prev_song, use_container_width=True)

    with c2:
        st.button("下一首", on_click=next_song, use_container_width=True)

    # 播放当前索引对应的音频（核心：同步索引）
    st.audio(
        music_list[st.session_state['ind']]['audio_url'],  # 读取当前索引的音频URL
        format='audio/mp3',  # 指定音频格式，提升兼容性
        autoplay=False  # 关闭自动播放（浏览器通常限制自动播放音频）
    )

    # 功能说明区域
    st.header('音乐播放器功能说明')
    st.text('1.播放/暂停：点击音频组件中间的按钮控制音乐播放')
    st.text('2.切歌功能：点击「上一首/下一首」按钮，同步切换封面和歌曲')
    st.text('3.歌曲列表：当前支持3首歌曲循环切换')

    # 示例代码展示
    python_code = '''享受音乐
    '''
    st.code(python_code, language='python')

# ========== 4. 个人简历生成器模块 ==========
elif selected_module == "个人简历生成器":
    st.title("🎨 个人简历生成器")
    st.markdown("---")

    # 初始化session_state（存储表单数据，新增头像字段）
    if "resume_data" not in st.session_state:
        st.session_state.resume_data = {
            "姓名": "",
            "职位": "",
            "电话": "",
            "邮箱": "",
            "地址": "",
            "出生日期": "",
            "性别": "男",
            "学历": "本科",
            "期望职位": "",
            "技能": "",
            "工作经验": "1年",
            "期望薪资": (10000, 20000),
            "个人简介": "这个人很神秘，没有留下任何介绍。",
            "avatar": None
        }

    col_form, col_preview = st.columns([1, 2])

    with col_form:
        st.title("个人信息表单")

        # 基础信息
        st.session_state.resume_data["姓名"] = st.text_input("姓名", value=st.session_state.resume_data["姓名"])
        st.session_state.resume_data["职位"] = st.text_input("职位", value=st.session_state.resume_data["职位"])
        st.session_state.resume_data["电话"] = st.text_input("电话", value=st.session_state.resume_data["电话"])
        st.session_state.resume_data["邮箱"] = st.text_input("邮箱", value=st.session_state.resume_data["邮箱"])
        st.session_state.resume_data["地址"] = st.text_input("地址", value=st.session_state.resume_data["地址"])
        st.session_state.resume_data["出生日期"] = st.date_input("出生日期", value=None)

        # 性别选择
        st.session_state.resume_data["性别"] = st.radio(
            "性别",
            ["男", "女", "其他"],
            index=0 if st.session_state.resume_data["性别"]=="男" else 1 if st.session_state.resume_data["性别"]=="女" else 2
        )

        # 学历/期望职位
        st.session_state.resume_data["学历"] = st.selectbox(
            "学历",
            ["本科", "硕士", "博士", "大专"],
            index=["本科", "硕士", "博士", "大专"].index(st.session_state.resume_data["学历"])
        )
        st.session_state.resume_data["期望职位"] = st.text_input("期望职位", value=st.session_state.resume_data["期望职位"])

        st.session_state.resume_data["技能"] = st.text_input("技能（用,分隔）", value=st.session_state.resume_data["技能"])
        st.session_state.resume_data["工作经验"] = st.selectbox(
            "工作经验",
            ["1年", "2年", "3年+"],
            index=["1年", "2年", "3年+"].index(st.session_state.resume_data["工作经验"])
        )

        st.session_state.resume_data["期望薪资"] = st.slider(
            "期望薪资范围",
            min_value=5000,
            max_value=50000,
            value=st.session_state.resume_data["期望薪资"]
        )

        st.session_state.resume_data["个人简介"] = st.text_area(
            "个人简介",
            value=st.session_state.resume_data["个人简介"],
            height=100
        )

        st.markdown("---")
        st.subheader("大头照上传")
        uploaded_avatar = st.file_uploader(
            "选择图片（支持jpg/png）",
            type=["jpg", "jpeg", "png"],
            accept_multiple_files=False
        )

        if uploaded_avatar is not None:
            avatar_image = Image.open(uploaded_avatar)
            st.session_state.resume_data["avatar"] = avatar_image
            st.image(avatar_image, caption="已上传的头像", width=150)
        elif st.session_state.resume_data["avatar"] is not None:
            st.image(st.session_state.resume_data["avatar"], caption="已上传的头像", width=150)
        else:
            st.info("请上传一张图片作为大头照")

    with col_preview:
        st.title("简历实时预览")
        st.markdown("---")  # 分割线

        avatar_col, name_col = st.columns([1, 4])
        with avatar_col:
            if st.session_state.resume_data["avatar"] is not None:
                st.image(
                    st.session_state.resume_data["avatar"],
                    caption="大头照",
                    width=200
                )
            else:
                st.image(
                    "https://via.placeholder.com/200x200?text=暂无头像",
                    caption="暂无大头照",
                    width=200
                )
        with name_col:
            st.markdown(f"<h1 style='margin-top: 200px;'>{st.session_state.resume_data['姓名'] or '未填写姓名'}</h1>", unsafe_allow_html=True)
            st.markdown(f"<h3>{st.session_state.resume_data['职位'] or '未填写职位'}</h3>", unsafe_allow_html=True)

        st.markdown("---")

        st.subheader("基本信息")
        preview_cols = st.columns(2)
        with preview_cols[0]:
            st.write(f"**姓名：** {st.session_state.resume_data['姓名'] or '未填写'}")  # 新增姓名
            st.write(f"**性别：** {st.session_state.resume_data['性别']}")
            st.write(f"**学历：** {st.session_state.resume_data['学历']}")
            st.write(f"**工作经验：** {st.session_state.resume_data['工作经验']}")
        with preview_cols[1]:
            st.write(f"**期望薪资：** {st.session_state.resume_data['期望薪资'][0]}-{st.session_state.resume_data['期望薪资'][1]}元")
            st.write(f"**出生日期：** {st.session_state.resume_data['出生日期'] if st.session_state.resume_data['出生日期'] else '未填写'}")
            st.write(f"**期望职位：** {st.session_state.resume_data['期望职位'] or '未填写'}")

        st.markdown("#### 联系方式")
        st.write(f"**电话：** {st.session_state.resume_data['电话'] or '未填写'}")
        st.write(f"**邮箱：** {st.session_state.resume_data['邮箱'] or '未填写'}")
        st.write(f"**地址：** {st.session_state.resume_data['地址'] or '未填写'}")

        st.markdown("---")

        st.subheader("个人简介")
        st.write(st.session_state.resume_data["个人简介"])

        st.markdown("---")

        st.subheader("技能")
        skills = st.session_state.resume_data["技能"].split(",") if st.session_state.resume_data["技能"] else ["暂无"]
        st.write("、".join(skills))

# ========== 5. 无敌少侠视频播放模块 ==========
elif selected_module == "无敌少侠视频播放":
    st.title('无敌少侠')
    video_arr = [
             {
                  'url':'https://upos-sz-mirrorcos.bilivideo.com/upgcxcode/39/81/33327548139/33327548139-1-192.mp4?e=ig8euxZM2rNcNbRVhwdVhwdlhWdVhwdVhoNvNC8BqJIzNbfq9rVEuxTEnE8L5F6VnEsSTx0vkX8fqJeYTj_lta53NCM=&oi=144233936&trid=4dcacaa315b04898b0ebe22e514ec8fO&nbs=1&gen=playurlv3&os=08hbv&og=hw&uipk=5&platform=html5&mid=0&deadline=1765770957&upsig=3b17d97d4aef61c5afc51433881acdb3&uparams=e,oi,trid,nbs,gen,os,og,uipk,platform,mid,deadline&bvc=vod&nettype=1&bw=751669&build=7330300&dl=0&f=O_0_0&agrr=1&buvid=&orderid=0,3',
                  'title':'无敌少侠 第1集',
              },
             {
                  'url':'https://upos-sz-mirrorcos.bilivideo.com/upgcxcode/50/86/34557988650/34557988650-1-192.mp4?e=ig8euxZM2rNcNbRVhwdVhwdlhWdVhwdVhoNvNC8BqJIzNbfq9rVEuxTEnE8L5F6VnEsSTx0vkX8fqJeYTj_lta53NCM=&og=hw&platform=html5&trid=6d03516ca02a49f88a316c0d23b86eaO&deadline=1765770988&nbs=1&os=estghw&mid=0&uipk=5&oi=2067284620&gen=playurlv3&upsig=9a27c44e4947511c7a672c3df6bbd9de&uparams=e,og,platform,trid,deadline,nbs,os,mid,uipk,oi,gen&bvc=vod&nettype=1&bw=490645&buvid=&build=7330300&dl=0&f=O_0_0&agrr=1&orderid=0,3',
                  'title':'无敌少侠 第2集',
              },
             {
                  'url':'https://upos-sz-mirrorcos.bilivideo.com/upgcxcode/21/08/429200821/429200821-1-208.mp4?e=ig8euxZM2rNcNbRBhzdVhwdlhWUzhwdVhoNvNC8BqJIzNbfq9rVEuxTEnE8L5F6VnEsSTx0vkX8fqJeYTj_lta53NCM=&trid=0e8c230dd7dd49429b771f4faa9d8b9O&mid=0&nbs=1&gen=playurlv3&og=cos&oi=1385955528&uipk=5&deadline=1765771028&platform=html5&os=estgcos&upsig=22fef219a4bc179d40507ef119094264&uparams=e,trid,mid,nbs,gen,og,oi,uipk,deadline,platform,os&bvc=vod&nettype=1&bw=1224515&buvid=&build=7330300&dl=0&f=O_0_0&agrr=1&orderid=0,3',
                  'title':'无敌少侠 第3集',
              }]

    main_character = {
        'name': '马克·格雷森（无敌少侠）',
        'intro': '本作品核心主角，普通青少年，17岁觉醒超能力，父亲是宇宙最强英雄“全能人”。他在成长过程中逐渐认清父亲的真面目，在亲情与正义间挣扎，最终成长为守护地球的英雄。',
        'img': 'https://tse3-mm.cn.bing.net/th/id/OIP-C.Y3X3gNcFwlqfMYWfbMGuOwHaEK?w=260&h=180&c=7&r=0&o=7&cb=ucfimg2&pid=1.7&rm=3&ucfimg=1'
    }

    if 'ind' not in st.session_state:
         st.session_state['ind'] = 0

    st.video(video_arr[st.session_state['ind']]['url'], autoplay=True)

    st.write('### 主角介绍')
    st.image(main_character['img'], width=100)
    st.write(f'**{main_character["name"]}**')
    st.write(main_character['intro'])

    def play(i):
          st.session_state['ind'] = int(i)

    for i in range(len(video_arr)):
          st.button('第'+str(i+1)+'集',use_container_width=True,on_click=play,args=(i,))