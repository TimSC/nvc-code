import sys
import getopt
sys.path.append("dataFile")
from TableStoreFile import *
from TableJoined import *
from numpy import *

category = 'agree'
if len(sys.argv) > 1:
	category = sys.argv[1]
data = []
data.append(CreateTableForFile("../data/predict-"+category+"0.t2"))
data.append(CreateTableForFile("../data/predict-"+category+"1.t2"))
data.append(CreateTableForFile("../data/predict-"+category+"2.t2"))
data.append(CreateTableForFile("../data/predict-"+category+"3.t2"))
data.append(CreateTableForFile("../data/predict-"+category+"4.t2"))
data.append(CreateTableForFile("../data/predict-"+category+"5.t2"))
data.append(CreateTableForFile("../data/predict-"+category+"6.t2"))
data.append(CreateTableForFile("../data/predict-"+category+"7.t2"))

#print data.NumRows(), data.NumCols()
#dataTable = array(data.GetTable())
#print dataTable[:,0]

import matplotlib
import matplotlib.pyplot as plt

fig = plt.figure()
ax = fig.add_subplot(111)

format = ['bo','ro','ko','go','co','mo','yo','wo']
count = 0

for da in data:
	dataTable = array(da.GetTable())
	form = 'bo'
	if count < len(format):
		form = format[count]
	ax.plot(dataTable[:,1], dataTable[:,0], form)
	count = count + 1
ax.set_title(category)
ax.set_xlabel("True")
ax.set_ylabel("Predicted")
ax.set_xlim(0.0,1.0)
ax.set_ylim(0.0,1.0)
ax.set_aspect('equal')
plt.show()

