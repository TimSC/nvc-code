
#ifndef STATS_H_
#define STATS_H_

#include <math.h>
#include <vector>
#include <list>
#include <iostream>
#include <exception>
#include <stdexcept>
#include <cmath>
#include <stdlib.h>
using namespace std;

template <class T,class U> void ShellSort(vector<T> &a, vector<U> &freq)
{
	//Based on the Shell Sort algorithm
	//Shell, D.L. (1959). "A high-speed sorting procedure". Communications of the ACM 2 (7): 30–32
	//Based on the code from
	//http://en.wikipedia.org/wiki/Shell_sort

	if(a.size()!=freq.size()) return;

	int i, j, increment; T temp; U tempFreq;
  	increment = a.size() / 2;
 
  	while (increment > 0)
  	{ 
		for (i = increment; i < (int)a.size(); i++)
    		{ 
			j = i;
			temp = a[i];
			tempFreq = freq[i];
			while ((j >= increment) && (a[j-increment] > temp))
			{ 
				a[j] = a[j - increment];
				freq[j] = freq[j- increment];
				j = j - increment;
      			}
      		a[j] = temp;
		freq[j] = tempFreq;
    	}
 
    	if (increment == 2)
       		increment = 1;
    	else 
       		increment = (int) (increment / 2.2);
	}
}

template <class T> void ShellSort(vector<T> &a)
{ 
	//Based on the Shell Sort algorithm
	//Shell, D.L. (1959). "A high-speed sorting procedure". Communications of the ACM 2 (7): 30–32
	//Based on the code from
	//http://en.wikipedia.org/wiki/Shell_sort
	int i, j, increment; T temp;
  	increment = a.size() / 2;
 
  	while (increment > 0)
  	{ 
		for (i = increment; i < (int)a.size(); i++)
    		{ 
			j = i;
			temp = a[i];
			while ((j >= increment) && (a[j-increment] > temp))
			{ 
				a[j] = a[j - increment];
				j = j - increment;
      			}
      		a[j] = temp;
    	}
 
    	if (increment == 2)
       		increment = 1;
    	else 
       		increment = (int) (increment / 2.2);
	}
}

template <class T,class U> void MultiShellSort(vector<T> &primary, vector<U> &secondary)
{ 
	//Based on the Shell Sort algorithm
	//Shell, D.L. (1959). "A high-speed sorting procedure". Communications of the ACM 2 (7): 30–32
	//Based on the code from
	//http://en.wikipedia.org/wiki/Shell_sort
	if(primary.size() != secondary.size()) throw runtime_error("Columns must have equal length");
	int i, j, increment; T temp; U temp2;
  	increment = primary.size() / 2;
 
  	while (increment > 0)
  	{ 
		for (i = increment; i < (int)primary.size(); i++)
    		{ 
			j = i;
			temp = primary[i]; temp2 = secondary[i];
			while ((j >= increment) && (primary[j-increment] > temp))
			{ 
				primary[j] = primary[j - increment];
				secondary[j] = secondary[j - increment];
				j = j - increment;
      			}
      		primary[j] = temp;
		secondary[j] = temp2;
    	}
 
    	if (increment == 2)
       		increment = 1;
    	else 
       		increment = (int) (increment / 2.2);
	}
}



template <class T,class U> T Median(vector<T> a, vector<U> freq)
{
	if(a.size()!=freq.size()) return (T)-1.0;

	//Sort list	
	ShellSort<T,U> (a,freq);

	//Get total of frequency
	U freqTotal = (U)0.0;
	for(unsigned int i=0;i<freq.size();i++)
		freqTotal += freq[i];

	//Get mid point
	U midPoint = freqTotal / (U)2.0;

	//Step through to find mid point
	freqTotal = (U)0.0;
	for(unsigned int i=0;i<freq.size();i++)
	{
		freqTotal += freq[i];
		if(freqTotal > midPoint)
		{
			//Mid point exceeded
			return a[i];
		}
		if(freqTotal == midPoint)
		{
			//Mid point between two values
			//Take mean of two middle values
			return (a[i] + a[i+1]) / (T)2.0;
		}
	}
	return (T)-1.0;
}

template <class T> T Median(vector<T> &a)
{
	//Assume each value has a frequency of one
	vector<T> freq;
	while(freq.size() < a.size())
		freq.push_back((T)1.0);

	return Median<T,T> (a,freq);
}

template <class T> T Max(vector<T> &a)
{
	T max;
	bool maxSet = 0;
	for(unsigned int i=0;i<a.size();i++)
	{
		if(!maxSet)
		{
			max = a[i];
			maxSet = 1;
			continue;
		}
		if(max < a[i])
		{
			max = a[i];
			continue;
		}
	}

	return max;
}

template <class T> T Min(vector<T> &a)
{
	T min;
	bool minSet = 0;
	for(unsigned int i=0;i<a.size();i++)
	{
		if(!minSet)
		{
			min = a[i];
			minSet = 1;
			continue;
		}
		if(min > a[i])
		{
			min = a[i];
			continue;
		}
	}

	return min;
}


template <class T,class U> T Mean(vector<T> &a, vector<U> &freq)
{
	if(a.size()!=freq.size()) return (T)-1.0;

	//Get total of frequency
	U freqTotal = (U)0.0;
	for(unsigned int i=0;i<freq.size();i++)
		freqTotal += freq[i];

	T meanTotal = (T)0.0;
	for(unsigned int i=0;i<freq.size();i++)
	{
		meanTotal += a[i] * freq[i];
	}

	return meanTotal / (T)freqTotal;
}

template <class T> T Mean(vector<T> &a)
{
	if(a.size() == 0) throw runtime_error("Mean of zero length list not defined");

	T meanTotal = (T)0.0;
	for(unsigned int i=0;i<a.size();i++)
	{
		meanTotal += a[i];
	}

	return meanTotal / (T)a.size();
}

template <class T> T StandardDev(vector<T> &a)
{
	if(a.size() < 2) throw runtime_error("Needs at least two points to estimate");

	T mean = Mean<T>(a);

	T meanTotal = (T)0.0;
	for(unsigned int i=0;i<a.size();i++)
	{
		meanTotal += pow(a[i] - mean,2.0);
	}

	return pow(meanTotal / (T)(a.size() - 1),0.5);
}

template <class T,class U> T Covariance(vector<T> &x, vector<U> &y)
{
	if(x.size()!=y.size()) throw runtime_error("Covariance of zero length list not defined");

	T meanX = Mean(x);
	T meanY = Mean(y);

	T sum = (T)0.0;
	for(unsigned int i=0;i<x.size();i++)
	{
		sum += (x[i] - meanX) * (y[i] - meanY);
	}
	
	return sum / (T)(x.size()-1);
}

template <class T> vector<vector <T> > Covariance(vector<vector <T> > &x)
{
	unsigned int dimenstions = x.size();
	if(dimenstions == 0) throw runtime_error("Matrix dimension has zero size");
	unsigned int values = x[0].size();
	if(values == 0) throw runtime_error("Matrix dimension has zero size");

	//Calculate mean for each axis
	vector<T> means;
	for(unsigned int i=0;i<dimenstions;i++)
	{
		means.push_back(Mean(x[i]));
		//cout << "mean " <<Mean(x[i]) << endl;
	}

	//Calcute covariances
	vector<vector <T> > out;
	for(unsigned int i=0;i<dimenstions;i++)
	{
		vector <T> outRow;
		vector<T> &vals = x[i];
		if(vals.size() != values) throw runtime_error("Matrix size inconsistent");
		
		for(unsigned int j=0;j<dimenstions;j++)
		{
			vector<T> &vals2 = x[j];
			//cout << "vals " << vals2.size() << endl;
			//exit(0);
			if(vals2.size() != values) throw runtime_error("Matrix size inconsistent");
			T sum = (T)0.0;
			for(unsigned int k=0;k<values;k++)
			{
				sum += (vals[k] - means[i]) * (vals2[k] - means[j]);
				//cout << "+= ("<<vals[k]<<"-"<<means[i]<<")*("<<vals2[k]<<"-"<<means[j]<<")\n";
			}
			//cout << "push"<<(sum / (T)(values-1))<<"\n";
			outRow.push_back(sum / (T)(values-1));
		}
		//cout << "row size2 " << outRow.size() << endl;
		out.push_back(outRow);
	}
	//cout << "zzz2 " << out[0].size() << endl;

	return out;
}

template <class T> T Variance(vector<T> &x)
{
	return Covariance<T,T>(x,x);
}

template <class T,class U> T Correlation(vector<T> &x, vector<U> &y)
{
	if(x.size()!=y.size()){cout << "x.size=" << x.size() << endl;
		cout << "y.size="<< y.size() << endl; throw runtime_error("Lists must be of equal length");};

	vector<T> xy = x;
	vector<T> x2 = x;
	vector<U> y2 = y;
	for(unsigned int i=0;i<x.size();i++)
	{
		xy[i] *= y[i];
		x2[i] *= x[i];
		y2[i] *= y[i];
	}

	T meanX = Mean(x);
	U meanY = Mean(y);
	T meanX2 = Mean(x2);
	T meanXY = Mean(xy);
	U meanY2 = Mean(y2);

	return (meanXY - meanX * meanY) / (pow(meanX2 - meanX * meanX,0.5) * pow(meanY2 - meanY * meanY,0.5));
}

template <class T,class U> T AverageDifference(vector<T> &x, vector<U> &y)
{
	if(x.size()!=y.size()){cout << "x.size=" << x.size() << endl;
		cout << "y.size="<< y.size() << endl; throw runtime_error("Lists must be of equal length");};

	vector<T> diff = x;
	for(unsigned int i=0;i<x.size();i++)
	{
		diff[i] = fabs(x[i] - y[i]);
		
	}

	return Mean(diff);
}


template <class T, class U> T VectorDotProd(vector<T> &x, vector<U> &y)
{
	if(x.size()!=y.size()){cout << "x.size=" << x.size() << endl;
		cout << "y.size="<< y.size() << endl; throw runtime_error("Lists must be of equal length");};
	T total;	
	for(unsigned int i=0;i<x.size();i++)
	{
		total += x[i] * y[i];
	}
	return total;
}

template <class T> vector<T> VectorCrossProd(vector<T> &x, vector<T> &y)
{
	if(x.size()!=3 || y.size() != 3){cout << "x.size=" << x.size() << endl;
	{
		cout << "y.size="<< y.size() << endl; throw runtime_error("Cross product only implemented for 3 components");};
	}
	vector<T> out;
	out.push_back(x[1]*y[2] - x[2]*y[1]);
	out.push_back(x[2]*y[0] - x[0]*y[2]);
	out.push_back(x[0]*y[1] - x[1]*y[0]);
	return out;
}

template <class T> vector<T> CentreAtOrigin(vector<T> &x)
{
	if(x.size()==0){cout << "x.size=" << x.size() << endl;
		throw runtime_error("Function not defined for zero sized list");};

	vector<T> out = x;
	T mean = Mean(x);
	for(unsigned int i=0;i<x.size();i++)
	{
		out[i] -= mean;
	}

	return out;
}

template <class T>
class OnlineStats
{
public:
	//From Donald E. Knuth (1998). The Art of Computer Programming, volume 2: 
	//Seminumerical Algorithms, 3rd edn., p. 232. Boston: Addison-Wesley.
	unsigned long int n;
	T mean;
	T m2;

	OnlineStats()
	{
		n = 0.0;
		mean = 0.0;
		m2 = 0.0;
	}
	virtual ~OnlineStats(){};

	OnlineStats(const OnlineStats &a) {OnlineStats::operator=(a);}
	virtual OnlineStats& operator=(const OnlineStats &a)
	{
		n = a.n;
		mean = a.mean;
		m2 = a.m2;
		return *this;
	}

	void Num(T in)
	{
		//cout << "in " << in << endl;
		if ( std::isinf( in )) throw invalid_argument("Argument is infinate");
		if ( std::isnan( in )) throw invalid_argument("Argument is not a number");

		n ++;
		T delta = in - mean;
		mean += delta / (T)n;
		m2 += delta * (in - mean);
	}

	T Mean() {return mean;}
	T SampleVariance() {return m2 / (T)n;}
	T GlobalVariance() {return m2 / ((T)n - (T)1.0);}
	T StdDev() {return pow(SampleVariance(),0.5);}
};

template <class T> T EntropyE(vector<T> input)
{
	T result = 0.0;
	for(unsigned int i=0;i<input.size();i++)
	{
		if(input[i] == 0.0)
		{
			//Term value taken to be zero
		}
		else
		{
			result -= input[i] * log(input[i]); 
		}
	}
	return result;
}

template <class T> void RandomSubset(list<T> in, unsigned int numInGroup1, list<T> &group1Out, list<T> &group2Out)
{
	group1Out.clear();
	group2Out.clear();
	
	//Extract specified number of random examples
	for(unsigned int i=0;i<numInGroup1;i++)
	{
		//Iterate to random offset
		unsigned int offset = rand() % in.size();
		typename std::list<T>::iterator it = in.begin();
		for(unsigned int j=0;j<offset;j++)
			it++;

		//Move this offset to group1
		group1Out.push_back(*it);
		in.erase(it);
	}

	//Copy remainer to group2
	group2Out.swap(in);

}

template <class T> void Shuffle(list<T> &in)
{
	list<T> g1, g2;
	RandomSubset(in,in.size(),g1,g2);
	in.swap(g1);
}

template <class T> vector<T> ListToVector(list<T> &in)
{
	vector<T> out;
	for(typename list<T>::iterator it=in.begin();it!=in.end();it++)
		out.push_back(*it);
	return out;
}

template <class T> list<T> VectorToList(vector<T> &in)
{
	list<T> out;
	for(unsigned int i=0;i<in.size();i++)
		out.push_back(in[i]);
	return out;
}

template <class T> vector<T> GetUnique(vector<T> &in)
{
	list<T> temp=VectorToList<T>(in);
	temp.sort();
	temp.unique();
	return ListToVector<T>(temp);
}

#endif //STATS_H_

