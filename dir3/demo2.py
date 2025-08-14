from langchain_community.embeddings import DashScopeEmbeddings
from langchain_openai import ChatOpenAI
from langchain_core.documents import Document
from langchain_chroma import Chroma

import os

os.environ["OPENAI_API_KEY"] = "97b9526725234ab98bdc36536f78c45d.qge5iGM5zi2UF9F1"

# 构建langchain的聊天机器人
llm = ChatOpenAI(
    temperature=0.95,
    model="glm-4-plus",
    openai_api_key="97b9526725234ab98bdc36536f78c45d.qge5iGM5zi2UF9F1",  # 替换为你的实际 Key
    openai_api_base="https://open.bigmodel.cn/api/paas/v4/"
)



documents = [
    Document(
        page_content="精灵的系别、属性、性格、特性、血脉&技能池都会对对战产生影响",
        metadata={"section": "概述", "content_type": "对战机制说明"}
    ),
    Document(
        page_content="## 精灵系别\n1. 洛克王国世界一共有18种系别,每只精灵都有1~2个系别,本系加成(使用自身持有系别的技能时，威力提升25%,比如火系精灵使用火系技能原威力60变为75，使用非自身系别不变)\n``` text\n'普通-NORMAL','火-FIRE','水-WATER','电-ELECTRIC','草-GRASS','冰-ICE','武-FIGHTING','毒-POISON','地-GROUND','翼-FLYING','萌-FAIRY','虫-BUG','幽灵-GHOST','龙-DRAGON','恶魔-DARK','机械-MECHANICAL','光-LIGHT','幻-ILLUSION'.\n```",
        metadata={"section": "精灵系别", "content_type": "基础属性列表"}
    ),
    Document(
        page_content="2. 系别之间的克制说明-弱点与抗性\n``` text\n攻击方[水-WATER]-受击方[冰-ICE],伤害是0.50倍,\n攻击方[水-WATER]-受击方[龙-DRAGON],伤害是0.50倍,\n攻击方[水-WATER]-受击方[火-FIRE],伤害是2.00倍,\n攻击方[水-WATER]-受击方[草-GRASS],伤害是0.50倍,\n攻击方[水-WATER]-受击方[地-GROUND],伤害是2.00倍,\n攻击方[水-WATER]-受击方[机械-MECHANICAL],伤害是2.00倍,\n攻击方[毒-POISON]-受击方[萌-FAIRY],伤害是2.00倍,\n攻击方[毒-POISON]-受击方[幽灵-GHOST],伤害是0.50倍,\n攻击方[毒-POISON]-受击方[草-GRASS],伤害是2.00倍,\n攻击方[毒-POISON]-受击方[地-GROUND],伤害是0.50倍,\n攻击方[毒-POISON]-受击方[机械-MECHANICAL],伤害是0.50倍,\n攻击方[毒-POISON]-受击方[毒-POISON],伤害是0.50倍,\n攻击方[普通-NORMAL]-受击方[地-GROUND],伤害是0.50倍,\n攻击方[普通-NORMAL]-受击方[机械-MECHANICAL],伤害是0.50倍,\n攻击方[普通-NORMAL]-受击方[幽灵-GHOST],伤害是0.50倍,\n攻击方[机械-MECHANICAL]-受击方[水-WATER],伤害是0.50倍,\n攻击方[机械-MECHANICAL]-受击方[机械-MECHANICAL],伤害是0.50倍,\n攻击方[机械-MECHANICAL]-受击方[冰-ICE],伤害是2.00倍,\n攻击方[机械-MECHANICAL]-受击方[地-GROUND],伤害是2.00倍,\n攻击方[机械-MECHANICAL]-受击方[火-FIRE],伤害是0.50倍,\n攻击方[机械-MECHANICAL]-受击方[电-ELECTRIC],伤害是0.50倍,\n攻击方[机械-MECHANICAL]-受击方[萌-FAIRY],伤害是2.00倍,\n攻击方[光-LIGHT]-受击方[冰-ICE],伤害是0.50倍,\n攻击方[光-LIGHT]-受击方[草-GRASS],伤害是0.50倍,\n攻击方[光-LIGHT]-受击方[幽灵-GHOST],伤害是2.00倍,\n攻击方[光-LIGHT]-受击方[恶魔-DARK],伤害是2.00倍,\n攻击方[幻-ILLUSION]-受击方[毒-POISON],伤害是2.00倍,\n攻击方[幻-ILLUSION]-受击方[武-FIGHTING],伤害是2.00倍,\n攻击方[幻-ILLUSION]-受击方[幻-ILLUSION],伤害是0.50倍,\n攻击方[幻-ILLUSION]-受击方[光-LIGHT],伤害是0.50倍,\n攻击方[幻-ILLUSION]-受击方[机械-MECHANICAL],伤害是0.50倍,\n攻击方[冰-ICE]-受击方[机械-MECHANICAL],伤害是0.50倍,\n攻击方[冰-ICE]-受击方[冰-ICE],伤害是0.50倍,\n攻击方[冰-ICE]-受击方[地-GROUND],伤害是2.00倍,\n攻击方[冰-ICE]-受击方[草-GRASS],伤害是2.00倍,\n攻击方[冰-ICE]-受击方[翼-FLYING],伤害是2.00倍,\n攻击方[冰-ICE]-受击方[火-FIRE],伤害是0.50倍,\n攻击方[冰-ICE]-受击方[龙-DRAGON],伤害是2.00倍,\n攻击方[地-GROUND]-受击方[毒-POISON],伤害是2.00倍,\n攻击方[地-GROUND]-受击方[电-ELECTRIC],伤害是2.00倍,\n攻击方[地-GROUND]-受击方[冰-ICE],伤害是2.00倍,\n攻击方[地-GROUND]-受击方[草-GRASS],伤害是0.50倍,\n攻击方[地-GROUND]-受击方[火-FIRE],伤害是2.00倍,\n攻击方[地-GROUND]-受击方[武-FIGHTING],伤害是0.50倍,\n攻击方[草-GRASS]-受击方[虫-BUG],伤害是0.50倍,\n攻击方[草-GRASS]-受击方[龙-DRAGON],伤害是0.50倍,\n攻击方[草-GRASS]-受击方[火-FIRE],伤害是0.50倍,\n攻击方[草-GRASS]-受击方[翼-FLYING],伤害是0.50倍,\n攻击方[草-GRASS]-受击方[地-GROUND],伤害是2.00倍,\n攻击方[草-GRASS]-受击方[光-LIGHT],伤害是2.00倍,\n攻击方[草-GRASS]-受击方[机械-MECHANICAL],伤害是0.50倍,\n攻击方[草-GRASS]-受击方[毒-POISON],伤害是0.50倍,\n攻击方[草-GRASS]-受击方[水-WATER],伤害是2.00倍,\n攻击方[幽灵-GHOST]-受击方[恶魔-DARK],伤害是0.50倍,\n攻击方[幽灵-GHOST]-受击方[光-LIGHT],伤害是2.00倍,\n攻击方[幽灵-GHOST]-受击方[幻-ILLUSION],伤害是2.00倍,\n攻击方[幽灵-GHOST]-受击方[幽灵-GHOST],伤害是2.00倍,\n攻击方[幽灵-GHOST]-受击方[普通-NORMAL],伤害是0.50倍,\n攻击方[翼-FLYING]-受击方[虫-BUG],伤害是2.00倍,\n攻击方[翼-FLYING]-受击方[龙-DRAGON],伤害是0.50倍,\n攻击方[翼-FLYING]-受击方[电-ELECTRIC],伤害是0.50倍,\n攻击方[翼-FLYING]-受击方[武-FIGHTING],伤害是2.00倍,\n攻击方[翼-FLYING]-受击方[草-GRASS],伤害是2.00倍,\n攻击方[翼-FLYING]-受击方[地-GROUND],伤害是0.50倍,\n攻击方[翼-FLYING]-受击方[机械-MECHANICAL],伤害是0.50倍,\n攻击方[火-FIRE]-受击方[虫-BUG],伤害是2.00倍,\n攻击方[火-FIRE]-受击方[水-WATER],伤害是0.50倍,\n攻击方[火-FIRE]-受击方[机械-MECHANICAL],伤害是2.00倍,\n攻击方[火-FIRE]-受击方[冰-ICE],伤害是2.00倍,\n攻击方[火-FIRE]-受击方[地-GROUND],伤害是0.50倍,\n攻击方[火-FIRE]-受击方[草-GRASS],伤害是2.00倍,\n攻击方[火-FIRE]-受击方[龙-DRAGON],伤害是0.50倍,\n攻击方[武-FIGHTING]-受击方[冰-ICE],伤害是2.00倍,\n攻击方[武-FIGHTING]-受击方[毒-POISON],伤害是0.50倍,\n攻击方[武-FIGHTING]-受击方[幽灵-GHOST],伤害是0.50倍,\n攻击方[武-FIGHTING]-受击方[普通-NORMAL],伤害是2.00倍,\n攻击方[武-FIGHTING]-受击方[机械-MECHANICAL],伤害是2.00倍,\n攻击方[武-FIGHTING]-受击方[幻-ILLUSION],伤害是0.50倍,\n攻击方[武-FIGHTING]-受击方[地-GROUND],伤害是2.00倍,\n攻击方[武-FIGHTING]-受击方[翼-FLYING],伤害是0.50倍,\n攻击方[武-FIGHTING]-受击方[萌-FAIRY],伤害是0.50倍,\n攻击方[武-FIGHTING]-受击方[恶魔-DARK],伤害是2.00倍,\n攻击方[武-FIGHTING]-受击方[虫-BUG],伤害是0.50倍,\n攻击方[萌-FAIRY]-受击方[火-FIRE],伤害是0.50倍,\n攻击方[萌-FAIRY]-受击方[武-FIGHTING],伤害是2.00倍,\n攻击方[萌-FAIRY]-受击方[龙-DRAGON],伤害是2.00倍,\n攻击方[萌-FAIRY]-受击方[恶魔-DARK],伤害是2.00倍,\n攻击方[萌-FAIRY]-受击方[毒-POISON],伤害是0.50倍,\n攻击方[萌-FAIRY]-受击方[机械-MECHANICAL],伤害是0.50倍,\n攻击方[电-ELECTRIC]-受击方[草-GRASS],伤害是0.50倍,\n攻击方[电-ELECTRIC]-受击方[水-WATER],伤害是2.00倍,\n攻击方[电-ELECTRIC]-受击方[地-GROUND],伤害是0.50倍,\n攻击方[电-ELECTRIC]-受击方[翼-FLYING],伤害是2.00倍,\n攻击方[电-ELECTRIC]-受击方[电-ELECTRIC],伤害是0.50倍,\n攻击方[电-ELECTRIC]-受击方[龙-DRAGON],伤害是0.50倍,\n攻击方[龙-DRAGON]-受击方[龙-DRAGON],伤害是2.00倍,\n攻击方[龙-DRAGON]-受击方[机械-MECHANICAL],伤害是0.50倍,\n攻击方[恶魔-DARK]-受击方[恶魔-DARK],伤害是0.50倍,\n攻击方[恶魔-DARK]-受击方[武-FIGHTING],伤害是0.50倍,\n攻击方[恶魔-DARK]-受击方[幽灵-GHOST],伤害是2.00倍,\n攻击方[恶魔-DARK]-受击方[光-LIGHT],伤害是0.50倍,\n攻击方[恶魔-DARK]-受击方[毒-POISON],伤害是2.00倍,\n攻击方[恶魔-DARK]-受击方[萌-FAIRY],伤害是2.00倍,\n攻击方[虫-BUG]-受击方[毒-POISON],伤害是0.50倍,\n攻击方[虫-BUG]-受击方[恶魔-DARK],伤害是2.00倍,\n攻击方[虫-BUG]-受击方[萌-FAIRY],伤害是0.50倍,\n攻击方[虫-BUG]-受击方[武-FIGHTING],伤害是0.50倍,\n攻击方[虫-BUG]-受击方[火-FIRE],伤害是0.50倍,\n攻击方[虫-BUG]-受击方[翼-FLYING],伤害是0.50倍,\n攻击方[虫-BUG]-受击方[幽灵-GHOST],伤害是0.50倍,\n攻击方[虫-BUG]-受击方[草-GRASS],伤害是2.00倍,\n攻击方[虫-BUG]-受击方[幻-ILLUSION],伤害是2.00倍,\n攻击方[虫-BUG]-受击方[机械-MECHANICAL],伤害是0.50倍.\n```",
        metadata={"section": "系别克制关系", "content_type": "详细伤害系数表"}
    ),
    Document(
        page_content="2. 系别之间的克制规则总结：\n\t1. 受到弱点系别技能攻击，伤害x2\n\t2. 受到抵抗系别技能攻击，伤害x0.5\n\t3. 对于双系别的共同弱点，伤害x3;共同抵抗，则伤害÷3",
        metadata={"section": "系别克制关系", "content_type": "规则总结"}
    ),
    Document(
        page_content="其余伤害1倍",
        metadata={"section": "系别克制关系", "content_type": "默认规则"}
    ),
    Document(
        page_content="3. 特殊抗性\n\t1. 火系不会灼烧\n\t2. 冰系不会冻结\n\t3. 毒系不会中毒.",
        metadata={"section": "特殊抗性", "content_type": "属性效果免疫"}
    ),
    Document(
        page_content="## 精灵属性\n属性值包含6项，分别为生命、物攻、魔攻、物防、魔防、速度\n生命=[1.7x(种族值+初始个体值x6)+70-2.55x初始个体值]x性格修正+100\n其他=[1.1x(种族值+初始个体值x6)+10]x性格修正+50\n其中每种精灵的种族固定，6项属性值最多三项最少一项有初始个体值，初始个体值的范围在[7,8,9,10] 中选择",
        metadata={"section": "精灵属性", "content_type": "属性计算公式"}
    ),
    Document(
        page_content="## 精灵性格\n精灵性格一共有30项，其中每种性格对6项属性值的一项加成20%另一项减少10%",
        metadata={"section": "精灵性格", "content_type": "性格影响"}
    )
]

#实例化一个向量数空间
vector_store = Chroma.from_documents(documents,embedding=DashScopeEmbeddings())

#相似度的查询:返回相似的分数 分数越低相似度越高
print(vector_store.similarity_search_with_score('草系别'))