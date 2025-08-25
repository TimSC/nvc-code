
#Online variance
#Donald E. Knuth (1998). The Art of Computer Programming, volume 2: Seminumerical Algorithms, 3rd edn., p. 232. Boston: Addison-Wesley.
class OnlineVariance():
	def __init__(self):
		self.n = 0.0
		self.mean = 0.0
		self.M2 = 0.0
 
	def Data(self,x):
		self.n = self.n + 1
		delta = x - self.mean
		self.mean = self.mean + delta/self.n
		self.M2 = self.M2 + delta*(x - self.mean)  # This expression uses the new value of mean

	def VarianceN(self): return self.M2/self.n
	def Variance(self): return self.M2/(self.n - 1)
