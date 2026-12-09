import STCORE

def question(kind):
 return STCORE.menu('CARDS: QUESTION'if kind=='cards'else'EXPERIMENT > NEXT', [('1','ONE CARD: CHOOSE EVENT'if kind=='cards'else'CHOOSE EVENT'), ('2','ONE CARD: A AND B'if kind=='cards'else'A AND B'), ('3','ONE CARD: A OR B'if kind=='cards'else'A OR B'), ('4','ONE CARD: NOT A'if kind=='cards'else'NOT / COMPLEMENT'), ('5','SAMPLE SPACE'), ('6','TYPE EVENT EXPRESSION'), ('7','CHANGE EXPERIMENT DATA'), ('8','SEVERAL DRAWS: ONE TARGET')]+([('9','HAND: SUIT / RANK COUNTS'),('10','DRAW 1 / DRAW 2 / SEQUENCE')]if kind=='cards'else[]))
def experiment_session(kind,word=None):
 STCORE.call('STEXPER1','experiment_session',kind,word)
def experiment_indices(outcomes,kind,query):
 return STCORE.call('STEXPER1','experiment_indices',outcomes,kind,query)
def guided_event(kind,word=None):
 key=STCORE.menu('DESCRIBE EVENT', [('1','NUMBER / RANK'), ('2','ODD'), ('3','EVEN'), ('4','SUIT / COLOR'if kind=='cards'else'COIN SIDE'if kind=='coin'else'OUTCOME GROUP')]+([('5','FACE CARDS: J / Q / K'),('6','ANY CARD'),('7','NUMBER CARDS: 2 THROUGH 10')]if kind=='cards'else[]))
 if key=='0':
  return None
 if key in ('5','6','7'):
  return {'5':'FACE CARDS','6':'ANY','7':'NUMBER CARDS'}[key]
 if key in ('2','3'):
  return'ODD'if key=='2'else'EVEN'
 if key=='4':
  entries= [('1','HEARTS'), ('2','DIAMONDS'), ('3','CLUBS'), ('4','SPADES'), ('5','RED'), ('6','BLACK')]if kind=='cards'else [('1','HEADS'), ('2','TAILS')]if kind=='coin'else []
  if not entries:
   STCORE.view('NUMBERED OUTCOMES', ['USE NUMBER, ODD OR EVEN'])
   return None
  chosen=STCORE.menu('WHICH GROUP?',entries)
  return None if chosen=='0'else entries[int(chosen)-1][1]
 if word is None:
  word=STCORE.choice_pages('NUMBER WORDING', ((('EXACTLY','='), ('AT MOST','<='), ('AT LEAST','>='), ('LESS THAN','<'), ('MORE THAN','>'), ('BETWEEN','[]')),))
 if word is None:
  return None
 if kind=='roulette'and word=='=':
  return input('NUMBER (0 OR 00 ALLOWED): ').strip()
 event=STCORE.call('STBW2','read_event',word)
 if event is None:
  return None
 op,a,b=event
 if op in ('[]','()','[)','(]'):
  return ('>='if op[0]=='['else'>')+STCORE.exact_text(a)+' AND '+ ('<='if op[-1]==']'else'<')+STCORE.exact_text(b)
 return op+STCORE.exact_text(a)
