import pygame,random,copy
from pygame.locals import *

pygame.init()
size = 800,700
screen = pygame.display.set_mode(size)
pygame.display.set_caption('数字推盘')
text = pygame.font.SysFont('SimHei',32)

color1 = (0,0,255)
color2 = (0,0,255)
color3 = (0,0,255)
color4 = (0,0,255)

def get_boardtree(board):
     bt = []
     numbers = []
     for i in range(len(board)):
          for j in range(len(board[i])):
               if board[i][j] == 0:
                    if i!=0:
                         board[i-1][j],board[i][j] = board[i][j],board[i-1][j]
                         bt.append(copy.deepcopy(board))
                         numbers.append(board[i][j])
                         board[i-1][j],board[i][j] = board[i][j],board[i-1][j]
                    if i!=len(board[i])-1:
                         board[i+1][j],board[i][j] = board[i][j],board[i+1][j]
                         bt.append(copy.deepcopy(board))
                         numbers.append(board[i][j])
                         board[i+1][j],board[i][j] = board[i][j],board[i+1][j]
                    if j!=0:
                         board[i][j-1],board[i][j] = board[i][j],board[i][j-1]
                         bt.append(copy.deepcopy(board))
                         numbers.append(board[i][j])
                         board[i][j-1],board[i][j] = board[i][j],board[i][j-1]
                    if j!=len(board[i])-1:
                         board[i][j+1],board[i][j] = board[i][j],board[i][j+1]
                         bt.append(copy.deepcopy(board))
                         numbers.append(board[i][j])
                         board[i][j+1],board[i][j] = board[i][j],board[i][j+1]
     return bt,numbers#[board=[[],[],[]], ...]

def BFS(end,que,passed):#队列方法
     #路径数据
     #paths = []
     npaths = []
     #pa = []
     npa = [0]
     while que != []:
          h = que[0]#将打头节点踢出
          #if paths != []:
          if npaths != []:
               npa = npaths[0]
               #pa = paths[0]#新增节点继承打头被踢出节点
               npaths.pop(0)
               #paths.pop(0)
          que.pop(0)
          #pa.append(h)
          bt = get_boardtree(h)[0]
          ns = get_boardtree(h)[1]
          for i in range(len(bt)):#遍历打头节点
               if npaths != []:
                    if len(npaths[-1][1:]) > 14:
                         return
               #从踢出节点中向队列中添加节点
               if bt[i] not in passed:
                    que.append(bt[i])
                    #paths.append(pa.copy())
                    npaths.append(npa.copy()+[ns[i]])
                    passed.append(bt[i])
               #找到目标节点
               if bt[i] == end:
                    result = npaths[-1][1:]
                    return result#[int, ...] #直接返回结果

def solve_numberhuarong(board):
     bt = get_boardtree(board)[0]
     if board == [[1,2,3],[4,5,6],[7,8,0]]:
          return
     return BFS([[1,2,3],[4,5,6],[7,8,0]],[board],[board])
          
          
def randomhuarong(df,rboard):
     board = copy.deepcopy(rboard)
     for j in range(random.randint(200*df*df,400*df*df)):
          px,py = random.randint(0,df-1),random.randint(0,df-1)
          if len(board) != py+1 and board[py+1][px] == 0:
               board[py+1][px],board[py][px] = board[py][px],board[py+1][px]
          if py != 0 and board[py-1][px] == 0:
               board[py-1][px],board[py][px] = board[py][px],board[py-1][px]
          if len(board) != px+1 and board[py][px+1] == 0:
               board[py][px+1],board[py][px] = board[py][px],board[py][px+1]
          if px != 0 and board[py][px-1] == 0:
               board[py][px-1],board[py][px] = board[py][px],board[py][px-1]
     #board = [[8, 1, 3],[4, 0, 2],[7, 6, 5]]
     return board
     
def scdf(df):
     global sc,nxn,number,a,board,rboard,mboard,num
     num = 0
     rboard = []
     sc = 26
     nxn = str(df)+ ' x ' + str(df)
     a = sc//df
     number = pygame.font.SysFont('SimHei',sc*10//df)

     for i in range(df):
          rboard.append([])
          for j in range(df):
               if i == df-1 and j == df-1:
                    rboard[i].append(0)
                    break
               rboard[i].append((j+1)+i*df)
     board = randomhuarong(df,rboard)
     mboard = copy.deepcopy(board)
     
df = 3
scdf(df)
answer = 0


while True:
     #操作检测
     x = pygame.mouse.get_pos()[0]
     y = pygame.mouse.get_pos()[1]
     for event in pygame.event.get():
          if event.type == pygame.QUIT:
               pygame.quit()
          if event.type == MOUSEMOTION:
               color1 = (0,0,255)
               color2 = (0,0,255)
               color3 = (0,0,255)
               color4 = (0,0,255)
          if 600 < x < 714:
               if 80 < y < 120:color1 = (255,255,0)
               if 160 < y < 200:color2 = (255,255,0)
               if 240 < y < 280:color3 = (255,255,0)
          if 600 <x < 680 and 320 < y < 360:
               color4 = (255,255,0)
          if event.type ==  MOUSEBUTTONDOWN:
               if 20 < x < 500 and 20 < y <500:
                    px,py= (x-20)//(480//df),(y-20)//(480//df)
                    if len(board) != py+1 and board[py+1][px] == 0:
                         board[py+1][px],board[py][px] = board[py][px],board[py+1][px]
                         num+=1
                    if py != 0 and board[py-1][px] == 0:
                         board[py-1][px],board[py][px] = board[py][px],board[py-1][px]
                         num+=1
                    if len(board) != px+1 and board[py][px+1] == 0:
                         board[py][px+1],board[py][px] = board[py][px],board[py][px+1]
                         num+=1
                    if px != 0 and board[py][px-1] == 0:
                         board[py][px-1],board[py][px] = board[py][px],board[py][px-1]
                         num+=1
               else:
                    answer = 0
                    
               #再来一局
               if color1[0]:
                    scdf(df)
               #重新开始
               if color2[0]:
                    num = 0
                    board = copy.deepcopy(mboard)
               #查看答案
               if color3[0]:
                    screen.blit(text.render('计算中...',1,(255,0,0)),(30,600))
                    pygame.display.flip()
                    res = solve_numberhuarong(board)
                    if res == None:
                         print('难解')
                         answer = 1
                    else:
                         sres = []
                         for i in res:
                              sres.append(str(i)+',')
                         textres = ''.join(sres)
                         print(textres[:-1])
                         answer = 2
                         
               #nxn
               if color4[0]:
                    if df < 5:df +=1
                    else:df = 3
                    scdf(df)

     screen.fill((255,255,255))
     #文本
     screen.blit(text.render('再来一局',1,color1),(600,80))
     screen.blit(text.render('重新开始',1,color2),(600,160))
     screen.blit(text.render('查看答案',1,color3),(600,240))
     screen.blit(text.render(nxn,1,color4),(600,320))
     screen.blit(text.render('次数:'+str(num),1,(0,0,255)),(600,400))
     if answer == 1:
          screen.blit(text.render('难解',1,(255,0,0)),(30,550))
     elif answer == 2:
          screen.blit(text.render(textres[:-1],1,(255,0,0)),(30,550))
     #边框
     pygame.draw.rect(screen,(212,212,212),(20,20,480,480),0)
     pygame.draw.rect(screen,(0,110,232),(10,10,500,500),20)
     #拼块
     for i in range(len(board)):
          for j in range(len(board)):
               if board[i][j] == 0:continue
               b = 20 if len(str(board[i][j]))==1 else 6
               pygame.draw.rect(screen,(185,122,87),(20+480//df*j+a//2+a//2,20+480//df*i+a//2+a//2, 480//df-a-a,480//df-a-a),0)
               pygame.draw.rect(screen,(127,127,127),(20+480//df*j+a//2+a//2,20+480//df*i+a//2+a//2, 480//df-a-a,480//df-a-a),a)
               pygame.draw.rect(screen,(50,50,50),(20+480//df*j+a//2,20+480//df*i+a//2, 480//df-a,480//df-a),a)
               screen.blit(number.render(str(board[i][j]),1,(217,190,128)),(b+sc//df*7+480//df*(j),20+sc//df*4+480//df*(i)))
     if board == rboard:
          screen.blit(text.render('胜利',1,(255,128,0)),(600,480))
     #更新图像
     pygame.display.flip()
     #延迟2毫秒
     pygame.time.delay(2)
     
