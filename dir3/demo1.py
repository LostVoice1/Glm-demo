from langchain_community.chat_message_histories import ChatMessageHistory
from langchain_core.messages import HumanMessage
from langchain_core.prompts import PromptTemplate, ChatPromptTemplate, MessagesPlaceholder
from langchain_core.runnables import Runnable, RunnableWithMessageHistory
from langchain_openai import ChatOpenAI



# 构建langchain的聊天机器人
llm = ChatOpenAI(
    temperature=0.95,
    model="glm-4-plus",
    openai_api_key="97b9526725234ab98bdc36536f78c45d.qge5iGM5zi2UF9F1",  # 替换为你的实际 Key
    openai_api_base="https://open.bigmodel.cn/api/paas/v4/"
)

# 定义提示模板
pt1 = ChatPromptTemplate.from_messages([
    ('system', '你是一个回合制游戏洛克王国世界的游戏专家。'),
    MessagesPlaceholder(variable_name='my_msg')
])

# 得到链
chain = pt1 | llm

# 保存聊天历史记录

store = {} # 所有用户的聊天记录都保存在store key用的是每个用户的sessionId value 是记录


def get_session_history(session_id : str) :
    if session_id not in store:
        store[session_id] = ChatMessageHistory()
    return store[session_id]

do_message = RunnableWithMessageHistory(
    chain,
    get_session_history,
    input_messages_key='my_msg' #每次聊天时候发送msg的key
)

config = {'configurable' : {'session_id':'zs123'}} #给当前对话加一个session_id


#第一轮
resp1 = do_message.invoke(
    {'my_msg': [HumanMessage(content='洛克王国世界一共有18种系别,每只精灵都有1~2个系别,本系加成(使用自身持有系别的技能时，威力提升25%,比如火系精灵使用火系技能原威力60变为75，使用非自身系别不变) 普通-NORMAL,火-FIRE,水-WATER,电-ELECTRIC,草-GRASS,冰-ICE,武-FIGHTING,毒-POISON,地-GROUND,翼-FLYING,萌-FAIRY,虫-BUG,幽灵-GHOST,龙-DRAGON,恶魔-DARK,机械-MECHANICAL,光-LIGHT,幻-ILLUSION.系别之间的克制说明-弱点与抗性:攻击方[水-WATER]-受击方[冰-ICE],伤害是0.50倍,攻击方[水-WATER]-受击方[龙-DRAGON],伤害是0.50倍,攻击方[水-WATER]-受击方[火-FIRE],伤害是2.00倍,攻击方[水-WATER]-受击方[草-GRASS],伤害是0.50倍,攻击方[水-WATER]-受击方[地-GROUND],伤害是2.00倍,攻击方[水-WATER]-受击方[机械-MECHANICAL],伤害是2.00倍,攻击方[毒-POISON]-受击方[萌-FAIRY],伤害是2.00倍,攻击方[毒-POISON]-受击方[幽灵-GHOST],伤害是0.50倍,攻击方[毒-POISON]-受击方[草-GRASS],伤害是2.00倍,攻击方[毒-POISON]-受击方[地-GROUND],伤害是0.50倍,攻击方[毒-POISON]-受击方[机械-MECHANICAL],伤害是0.50倍,攻击方[毒-POISON]-受击方[毒-POISON],伤害是0.50倍,攻击方[普通-NORMAL]-受击方[地-GROUND],伤害是0.50倍,攻击方[普通-NORMAL]-受击方[机械-MECHANICAL],伤害是0.50倍,攻击方[普通-NORMAL]-受击方[幽灵-GHOST],伤害是0.50倍,攻击方[机械-MECHANICAL]-受击方[水-WATER],伤害是0.50倍,攻击方[机械-MECHANICAL]-受击方[机械-MECHANICAL],伤害是0.50倍,攻击方[机械-MECHANICAL]-受击方[冰-ICE],伤害是2.00倍,攻击方[机械-MECHANICAL]-受击方[地-GROUND],伤害是2.00倍,攻击方[机械-MECHANICAL]-受击方[火-FIRE],伤害是0.50倍,攻击方[机械-MECHANICAL]-受击方[电-ELECTRIC],伤害是0.50倍,攻击方[机械-MECHANICAL]-受击方[萌-FAIRY],伤害是2.00倍,攻击方[光-LIGHT]-受击方[冰-ICE],伤害是0.50倍,攻击方[光-LIGHT]-受击方[草-GRASS],伤害是0.50倍,攻击方[光-LIGHT]-受击方[幽灵-GHOST],伤害是2.00倍,攻击方[光-LIGHT]-受击方[恶魔-DARK],伤害是2.00倍,攻击方[幻-ILLUSION]-受击方[毒-POISON],伤害是2.00倍,攻击方[幻-ILLUSION]-受击方[武-FIGHTING],伤害是2.00倍,攻击方[幻-ILLUSION]-受击方[幻-ILLUSION],伤害是0.50倍,攻击方[幻-ILLUSION]-受击方[光-LIGHT],伤害是0.50倍,攻击方[幻-ILLUSION]-受击方[机械-MECHANICAL],伤害是0.50倍,攻击方[冰-ICE]-受击方[机械-MECHANICAL],伤害是0.50倍,攻击方[冰-ICE]-受击方[冰-ICE],伤害是0.50倍,攻击方[冰-ICE]-受击方[地-GROUND],伤害是2.00倍,攻击方[冰-ICE]-受击方[草-GRASS],伤害是2.00倍,攻击方[冰-ICE]-受击方[翼-FLYING],伤害是2.00倍,攻击方[冰-ICE]-受击方[火-FIRE],伤害是0.50倍,攻击方[冰-ICE]-受击方[龙-DRAGON],伤害是2.00倍,攻击方[地-GROUND]-受击方[毒-POISON],伤害是2.00倍,攻击方[地-GROUND]-受击方[电-ELECTRIC],伤害是2.00倍,攻击方[地-GROUND]-受击方[冰-ICE],伤害是2.00倍,攻击方[地-GROUND]-受击方[草-GRASS],伤害是0.50倍,攻击方[地-GROUND]-受击方[火-FIRE],伤害是2.00倍,攻击方[地-GROUND]-受击方[武-FIGHTING],伤害是0.50倍,攻击方[草-GRASS]-受击方[虫-BUG],伤害是0.50倍,攻击方[草-GRASS]-受击方[龙-DRAGON],伤害是0.50倍,攻击方[草-GRASS]-受击方[火-FIRE],伤害是0.50倍,攻击方[草-GRASS]-受击方[翼-FLYING],伤害是0.50倍,攻击方[草-GRASS]-受击方[地-GROUND],伤害是2.00倍,攻击方[草-GRASS]-受击方[光-LIGHT],伤害是2.00倍,攻击方[草-GRASS]-受击方[机械-MECHANICAL],伤害是0.50倍,攻击方[草-GRASS]-受击方[毒-POISON],伤害是0.50倍,攻击方[草-GRASS]-受击方[水-WATER],伤害是2.00倍,攻击方[幽灵-GHOST]-受击方[恶魔-DARK],伤害是0.50倍,攻击方[幽灵-GHOST]-受击方[光-LIGHT],伤害是2.00倍,攻击方[幽灵-GHOST]-受击方[幻-ILLUSION],伤害是2.00倍,攻击方[幽灵-GHOST]-受击方[幽灵-GHOST],伤害是2.00倍,攻击方[幽灵-GHOST]-受击方[普通-NORMAL],伤害是0.50倍,攻击方[翼-FLYING]-受击方[虫-BUG],伤害是2.00倍,攻击方[翼-FLYING]-受击方[龙-DRAGON],伤害是0.50倍,攻击方[翼-FLYING]-受击方[电-ELECTRIC],伤害是0.50倍,攻击方[翼-FLYING]-受击方[武-FIGHTING],伤害是2.00倍,攻击方[翼-FLYING]-受击方[草-GRASS],伤害是2.00倍,攻击方[翼-FLYING]-受击方[地-GROUND],伤害是0.50倍,攻击方[翼-FLYING]-受击方[机械-MECHANICAL],伤害是0.50倍,攻击方[火-FIRE]-受击方[虫-BUG],伤害是2.00倍,攻击方[火-FIRE]-受击方[水-WATER],伤害是0.50倍,攻击方[火-FIRE]-受击方[机械-MECHANICAL],伤害是2.00倍,攻击方[火-FIRE]-受击方[冰-ICE],伤害是2.00倍,攻击方[火-FIRE]-受击方[地-GROUND],伤害是0.50倍,攻击方[火-FIRE]-受击方[草-GRASS],伤害是2.00倍,攻击方[火-FIRE]-受击方[龙-DRAGON],伤害是0.50倍,攻击方[武-FIGHTING]-受击方[冰-ICE],伤害是2.00倍,攻击方[武-FIGHTING]-受击方[毒-POISON],伤害是0.50倍,攻击方[武-FIGHTING]-受击方[幽灵-GHOST],伤害是0.50倍,攻击方[武-FIGHTING]-受击方[普通-NORMAL],伤害是2.00倍,攻击方[武-FIGHTING]-受击方[机械-MECHANICAL],伤害是2.00倍,攻击方[武-FIGHTING]-受击方[幻-ILLUSION],伤害是0.50倍,攻击方[武-FIGHTING]-受击方[地-GROUND],伤害是2.00倍,攻击方[武-FIGHTING]-受击方[翼-FLYING],伤害是0.50倍,攻击方[武-FIGHTING]-受击方[萌-FAIRY],伤害是0.50倍,攻击方[武-FIGHTING]-受击方[恶魔-DARK],伤害是2.00倍,攻击方[武-FIGHTING]-受击方[虫-BUG],伤害是0.50倍,攻击方[萌-FAIRY]-受击方[火-FIRE],伤害是0.50倍,攻击方[萌-FAIRY]-受击方[武-FIGHTING],伤害是2.00倍,攻击方[萌-FAIRY]-受击方[龙-DRAGON],伤害是2.00倍,攻击方[萌-FAIRY]-受击方[恶魔-DARK],伤害是2.00倍,攻击方[萌-FAIRY]-受击方[毒-POISON],伤害是0.50倍,攻击方[萌-FAIRY]-受击方[机械-MECHANICAL],伤害是0.50倍,攻击方[电-ELECTRIC]-受击方[草-GRASS],伤害是0.50倍,攻击方[电-ELECTRIC]-受击方[水-WATER],伤害是2.00倍,攻击方[电-ELECTRIC]-受击方[地-GROUND],伤害是0.50倍,攻击方[电-ELECTRIC]-受击方[翼-FLYING],伤害是2.00倍,攻击方[电-ELECTRIC]-受击方[电-ELECTRIC],伤害是0.50倍,攻击方[电-ELECTRIC]-受击方[龙-DRAGON],伤害是0.50倍,攻击方[龙-DRAGON]-受击方[龙-DRAGON],伤害是2.00倍,攻击方[龙-DRAGON]-受击方[机械-MECHANICAL],伤害是0.50倍,攻击方[恶魔-DARK]-受击方[恶魔-DARK],伤害是0.50倍,攻击方[恶魔-DARK]-受击方[武-FIGHTING],伤害是0.50倍,攻击方[恶魔-DARK]-受击方[幽灵-GHOST],伤害是2.00倍,攻击方[恶魔-DARK]-受击方[光-LIGHT],伤害是0.50倍,攻击方[恶魔-DARK]-受击方[毒-POISON],伤害是2.00倍,攻击方[恶魔-DARK]-受击方[萌-FAIRY],伤害是2.00倍,攻击方[虫-BUG]-受击方[毒-POISON],伤害是0.50倍,攻击方[虫-BUG]-受击方[恶魔-DARK],伤害是2.00倍,攻击方[虫-BUG]-受击方[萌-FAIRY],伤害是0.50倍,攻击方[虫-BUG]-受击方[武-FIGHTING],伤害是0.50倍,攻击方[虫-BUG]-受击方[火-FIRE],伤害是0.50倍,攻击方[虫-BUG]-受击方[翼-FLYING],伤害是0.50倍,攻击方[虫-BUG]-受击方[幽灵-GHOST],伤害是0.50倍,攻击方[虫-BUG]-受击方[草-GRASS],伤害是2.00倍,攻击方[虫-BUG]-受击方[幻-ILLUSION],伤害是2.00倍,攻击方[虫-BUG]-受击方[机械-MECHANICAL],伤害是0.50倍。上面的关系都是单系别对单系别,单系别弱点2倍伤害,单系别抵抗1/2倍伤害。双系别弱点由2倍变为3倍伤害,双系别抵抗由1/2倍变为1/3倍伤害,其余伤害1倍 你要记住这些内容')],
       # 'language': '中文',
     },
    config = config
)

print(resp1.content)

#第二轮
resp2 = do_message.invoke(
    {'my_msg': [HumanMessage(
        content='那么火打虫草双系别是多少倍伤害')],
     #'language': '中文',
     },
    config = config
)
print(resp2.content)

#第三轮
for resp in do_message.stream(
        {'my_msg': [HumanMessage(
            content='火打火草双系别是多少倍伤害')],
            # 'language': '中文',
        },
        config=config
): print(resp.content,end='')
