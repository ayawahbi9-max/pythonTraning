from dataclasses import replace

from kerem_d.p import index, price

text = "the price is 28ILS inclduing tax"
index_start = text.index("is")+3
index_end = text.index("ILS")
price_text = text [index_start:index_end]
printe = ("test end")
