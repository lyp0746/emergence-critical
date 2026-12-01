# -*- coding: utf-8 -*-
"""emergence-critical 的构建配置（引擎见 _series/tools/bookkit/book.py）。"""

ROOT_NAME = 'emergence-critical'

FRONT = [
    ('总纲\u3000现实中不存在无限', 'front_finitude.html', 'finitude'),
    ('前言\u3000五本书，其实是同一件事', 'front_intro.html', 'intro'),
    ('怎么读这本书', 'front_howto.html', 'howto'),
]

BACK = [
    ('结语\u3000三个思想实验', 'back_epilogue.html', 'apxe'),
    ('本系列（九本书）', 'back_series.html', 'apxs'),
    ('附录 A\u3000形式化：推导与解析', 'appendix_a.html', 'apxA'),
    ('附录 B\u3000数据、实验与复算', 'appendix_b.html', 'apxB'),
    ('附录 C\u3000协议与稳健性', 'appendix_c.html', 'apxC'),
    ('附录 D\u3000可证伪登记簿', 'appendix_d.html', 'apxD'),
    ('附录 E\u3000工具与清单', 'appendix_e.html', 'apxE'),
    ('附录 F\u3000索引、符号与缺口', 'appendix_f.html', 'apxF'),
    ('参考文献', 'back_references.html', 'apxr'),
]

# 特性开关：默认全关；打开即改变版式，改前先量页数
MERGE_PARAGRAPHS = False
FORMULA_LAB = False
FLOW_TABLES = False
PART_ART = False
EXTRA_TERMS = False

# 引擎读取的键名（小写）
merge_paragraphs = MERGE_PARAGRAPHS
formula_lab = FORMULA_LAB
flow_tables = FLOW_TABLES
part_art = PART_ART
extra_terms = EXTRA_TERMS
front = FRONT
back = BACK
