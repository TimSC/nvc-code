#Shell, D.L. (1959). "A high-speed sorting procedure". Communications of the ACM 2 (7): 30-32. doi:10.1145/368370.368387
def ShellSort(a,b):
	inc = int(round(len(list(a))/2))
	while inc > 0:
		for i in range(inc, len(list(a))):
        		temp = a[i]
			temp2 = b[i]
        		j = i
        		while j >= inc and a[j - inc] > temp:
           			a[j] = a[j - inc]
				b[j] = b[j - inc]
           			j = j - inc
			a[j] = temp
			b[j] = temp2
		inc = int(round(float(inc) / 2.2))

