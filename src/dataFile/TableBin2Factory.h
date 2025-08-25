
#ifndef TABLE_BIN2_FACTORY_H
#define TABLE_BIN2_FACTORY_H

#include "TableBinFile2.h"
#include <boost/shared_ptr.hpp>

class TableInterface
{
public:
	TableInterface() {}
	virtual ~TableInterface() {}
	TableInterface(const TableInterface &a) {TableInterface::operator=(a);}
	virtual TableInterface& operator=(const TableInterface &a) {return *this;}

	virtual int Open(const char *filename) = 0;
	virtual int Save() {return -1;}
	virtual int SaveAs(const char *filename) {return -1;}

	virtual int NumRows() {return 0;}
	virtual int NumCols() {return 0;}
	virtual void Clear() {}
	virtual int PreallocateSize(unsigned int rows, unsigned int cols) {return -1;}

	virtual int SetRow(unsigned int rowNum, vector<double> &row) {return -1;}
	virtual int SetRow(unsigned int rowNum, vector<float> &row) {return -1;}
	virtual int SetRow(unsigned int rowNum, vector<int> &row) {return -1;}

	virtual int SetCol(unsigned int colNum, vector<double> &col) {return -1;}
	virtual int SetCol(unsigned int colNum, vector<float> &col) {return -1;}
	virtual int SetCol(unsigned int colNum, vector<int> &col) {return -1;}

	virtual int GetRow(unsigned int rowNum, vector<double> &rowOut) = 0;
	virtual int GetRow(unsigned int rowNum, vector<float> &rowOut) = 0;
	virtual int GetRow(unsigned int rowNum, vector<int> &rowOut) = 0;

	virtual int GetCol(unsigned int colNum, vector<double> &colOut) {return -1;}
	virtual int GetCol(unsigned int colNum, vector<float> &colOut) {return -1;}
	virtual int GetCol(unsigned int colNum, vector<int> &colOut) {return -1;}

	virtual int GetVal(unsigned int rowNum, unsigned int colNum, double &out) {return -1;}
	virtual int GetVal(unsigned int rowNum, unsigned int colNum, float &out) {return -1;}
	virtual int GetVal(unsigned int rowNum, unsigned int colNum, int &out) {return -1;}
};

//**** Vector Cast Templates

template <class A, class B> void CastVector(vector<A> &in, vector<B> &out)
{
	out.clear();
	for(unsigned int i=0;i<in.size();i++)
	{
		out.push_back(in[i]);
	}
}

inline int roundnum(double x)
{
   return int(x > 0.0 ? x + 0.5 : x - 0.5);
}

template <class A, class B> void CastVectorRound(vector<A> &in, vector<B> &out)
{
	out.clear();
	for(unsigned int i=0;i<in.size();i++)
	{
		out.push_back(roundnum(in[i]));
	}
}

//******* Floating point encoding

template <class A> class TableInterfaceF : public TableInterface
{
public:
	class TableBinFile2<A> table;

	TableInterfaceF() : TableInterface()
	{
		table.encoding = TableBinFile2<float>::Float;
	}
	virtual ~TableInterfaceF() {}
	TableInterfaceF(const TableInterfaceF &a) {TableInterfaceF::operator=(a);}
	virtual TableInterfaceF& operator=(const TableInterfaceF &a) {return *this;}

	virtual int Open(const char *filename) {return table.Open(filename);}
	virtual int Save() {return table.Save();}
	virtual int SaveAs(const char *filename) {return table.SaveAs(filename);}

	virtual int NumRows() {return table.NumRows();}
	virtual int NumCols() {return table.NumCols();}
	virtual void Clear() {table.Clear();}
	virtual int PreallocateSize(unsigned int rows, unsigned int cols) {return table.PreallocateSize(rows,cols);}

	virtual int SetRow(unsigned int rowNum, vector<double> &row)
	{vector<A> temp; CastVector<double, A>(row,temp); return table.SetRow(rowNum, temp);}
	virtual int SetRow(unsigned int rowNum, vector<float> &row) 
	{vector<A> temp; CastVector<float, A>(row,temp); return table.SetRow(rowNum, temp);}
	virtual int SetRow(unsigned int rowNum, vector<int> &row)
	{vector<A> temp; CastVector<int, A>(row,temp); return table.SetRow(rowNum, temp);}

	virtual int SetCol(unsigned int colNum, vector<double> &col)
	{vector<A> temp; CastVector<double, A>(col,temp); return table.SetCol(colNum, temp);}
	virtual int SetCol(unsigned int colNum, vector<float> &col) 
	{vector<A> temp; CastVector<float, A>(col,temp); return table.SetCol(colNum, temp);}
	virtual int SetCol(unsigned int colNum, vector<int> &col)
	{vector<A> temp; CastVector<int, A>(col,temp); return table.SetCol(colNum, temp);}

	virtual int GetRow(unsigned int rowNum, vector<double> &rowOut)
	{vector<A> temp; int ret = table.GetRow(rowNum, temp); CastVector<A, double>(temp,rowOut); return ret;}
	virtual int GetRow(unsigned int rowNum, vector<float> &rowOut) 
	{vector<A> temp; int ret = table.GetRow(rowNum, temp); CastVector<A, float>(temp,rowOut); return ret;}
	virtual int GetRow(unsigned int rowNum, vector<int> &rowOut)
	{vector<A> temp; int ret = table.GetRow(rowNum, temp); CastVectorRound<A, int>(temp,rowOut); return ret;}

	virtual int GetCol(unsigned int colNum, vector<double> &colOut)
	{vector<A> temp; int ret = table.GetRow(colNum, temp); CastVector<A, double>(temp,colOut); return ret;}
	virtual int GetCol(unsigned int colNum, vector<float> &colOut) 
	{vector<A> temp; int ret = table.GetRow(colNum, temp); CastVector<A, float>(temp,colOut); return ret;}
	virtual int GetCol(unsigned int colNum, vector<int> &colOut)
	{vector<A> temp; int ret = table.GetRow(colNum, temp); CastVectorRound<A, int>(temp,colOut); return ret;}

	virtual int GetVal(unsigned int rowNum, unsigned int colNum, double &out)
	{A temp; int ret = table.GetVal(rowNum,colNum,temp); out=temp; return ret;}
	virtual int GetVal(unsigned int rowNum, unsigned int colNum, float &out) 
	{A temp; int ret = table.GetVal(rowNum,colNum,temp); out=temp; return ret;}
	virtual int GetVal(unsigned int rowNum, unsigned int colNum, int &out)
	{A temp; 
	int ret = table.GetVal(rowNum,colNum,temp); 
	out=roundnum(temp); 
	return ret;}
};


class TableInterfaceF32 : public TableInterfaceF<float>
{
public:
	TableInterfaceF32() : TableInterfaceF<float>() {}
	virtual ~TableInterfaceF32() {}
	TableInterfaceF32(const TableInterfaceF32 &a) {TableInterfaceF32::operator=(a);}
	virtual TableInterfaceF32& operator=(const TableInterfaceF32 &a) {return *this;}

	virtual int SetRow(unsigned int rowNum, vector<float> &row) 
	{return table.SetRow(rowNum,row);}
	virtual int SetCol(unsigned int colNum, vector<float> &col) 
	{return table.SetCol(colNum,col);}
	virtual int GetRow(unsigned int rowNum, vector<float> &rowOut) 
	{return table.GetRow(rowNum,rowOut);}
	virtual int GetCol(unsigned int colNum, vector<float> &colOut) 
	{return table.GetCol(colNum,colOut);}
	virtual int GetVal(unsigned int rowNum, unsigned int colNum, float &out) 
	{return table.GetVal(rowNum,colNum,out);}
};

class TableInterfaceF64 : public TableInterfaceF<double>
{
public:
	TableInterfaceF64() : TableInterfaceF<double>() {}
	virtual ~TableInterfaceF64() {}
	TableInterfaceF64(const TableInterfaceF64 &a) {TableInterfaceF64::operator=(a);}
	virtual TableInterfaceF64& operator=(const TableInterfaceF64 &a) {return *this;}

	virtual int SetRow(unsigned int rowNum, vector<double> &row)
	{return table.SetRow(rowNum,row);}
	virtual int SetCol(unsigned int colNum, vector<double> &col)
	{return table.SetCol(colNum,col);}
	virtual int GetRow(unsigned int rowNum, vector<double> &rowOut)
	{return table.GetRow(rowNum,rowOut);}
	virtual int GetCol(unsigned int colNum, vector<double> &colOut)
	{return table.GetCol(colNum,colOut);}
	virtual int GetVal(unsigned int rowNum, unsigned int colNum, double &out)
	{return table.GetVal(rowNum,colNum,out);}

};

//******** Integer Encoding

template <class A> class TableInterfaceI : public TableInterface
{
public:
	class TableBinFile2<A> table;

	TableInterfaceI() : TableInterface()
	{
		table.encoding = TableBinFile2<float>::Int;
	}
	virtual ~TableInterfaceI() {};
	TableInterfaceI(const TableInterfaceI &a) {TableInterfaceI::operator=(a);};
	virtual TableInterfaceI& operator=(const TableInterfaceI &a) {return *this;};

	virtual int Open(const char *filename) {return table.Open(filename);};
	virtual int Save() {return table.Save();};
	virtual int SaveAs(const char *filename) {return table.SaveAs(filename);};

	virtual int NumRows() {return table.NumRows();};
	virtual int NumCols() {return table.NumCols();};
	virtual void Clear() {table.Clear();};
	virtual int PreallocateSize(unsigned int rows, unsigned int cols) {return table.PreallocateSize(rows,cols);};

	virtual int SetRow(unsigned int rowNum, vector<double> &row)
	{vector<A> temp; CastVectorRound<double, A>(row,temp); return table.SetRow(rowNum, temp);};
	virtual int SetRow(unsigned int rowNum, vector<float> &row) 
	{vector<A> temp; CastVectorRound<float, A>(row,temp); return table.SetRow(rowNum, temp);};
	virtual int SetRow(unsigned int rowNum, vector<int> &row)
	{vector<A> temp; CastVectorRound<int, A>(row,temp); return table.SetRow(rowNum, temp);};

	virtual int SetCol(unsigned int colNum, vector<double> &col)
	{vector<A> temp; CastVectorRound<double, A>(col,temp); return table.SetCol(colNum, temp);};
	virtual int SetCol(unsigned int colNum, vector<float> &col) 
	{vector<A> temp; CastVectorRound<float, A>(col,temp); return table.SetCol(colNum, temp);};
	virtual int SetCol(unsigned int colNum, vector<int> &col)
	{vector<A> temp; CastVectorRound<int, A>(col,temp); return table.SetCol(colNum, temp);};

	virtual int GetRow(unsigned int rowNum, vector<double> &rowOut)
	{vector<A> temp; int ret = table.GetRow(rowNum, temp); CastVector<A, double>(temp,rowOut); return ret;};
	virtual int GetRow(unsigned int rowNum, vector<float> &rowOut) 
	{vector<A> temp; int ret = table.GetRow(rowNum, temp); CastVector<A, float>(temp,rowOut); return ret;};
	virtual int GetRow(unsigned int rowNum, vector<int> &rowOut)
	{vector<A> temp; int ret = table.GetRow(rowNum, temp); CastVector<A, int>(temp,rowOut); return ret;};

	virtual int GetCol(unsigned int colNum, vector<double> &colOut)
	{vector<A> temp; int ret = table.GetRow(colNum, temp); CastVector<A, double>(temp,colOut); return ret;};
	virtual int GetCol(unsigned int colNum, vector<float> &colOut) 
	{vector<A> temp; int ret = table.GetRow(colNum, temp); CastVector<A, float>(temp,colOut); return ret;};
	virtual int GetCol(unsigned int colNum, vector<int> &colOut)
	{vector<A> temp; int ret = table.GetRow(colNum, temp); CastVector<A, int>(temp,colOut); return ret;};

	virtual int GetVal(unsigned int rowNum, unsigned int colNum, double &out)
	{A temp; int ret = table.GetVal(rowNum,colNum,temp); out=temp; return ret;};
	virtual int GetVal(unsigned int rowNum, unsigned int colNum, float &out) 
	{A temp; int ret = table.GetVal(rowNum,colNum,temp); out=temp; return ret;};
	virtual int GetVal(unsigned int rowNum, unsigned int colNum, int &out)	
	{A temp; int ret = table.GetVal(rowNum,colNum,temp); out=temp; return ret;};
};

class TableInterfaceI32 : public TableInterfaceI<int32_t>
{
public:
	TableInterfaceI32() : TableInterfaceI<int32_t>() {}
	virtual ~TableInterfaceI32() {}
	TableInterfaceI32(const TableInterfaceI32 &a) {TableInterfaceI32::operator=(a);}
	virtual TableInterfaceI32& operator=(const TableInterfaceI32 &a) {return *this;}

	//Methods specialised for int access (no casting required)
	virtual int SetRow(unsigned int rowNum, vector<int> &row)
	{return table.SetRow(rowNum,row);}
	virtual int SetCol(unsigned int colNum, vector<int> &col)
	{return table.SetCol(colNum,col);}
	virtual int GetRow(unsigned int rowNum, vector<int> &rowOut)
	{return table.GetRow(rowNum,rowOut);}
	virtual int GetCol(unsigned int colNum, vector<int> &colOut)
	{return table.GetCol(colNum,colOut);}
	virtual int GetVal(unsigned int rowNum, unsigned int colNum, int &out)	
	{return table.GetVal(rowNum,colNum,out);}
};

//********** Factory for tables

class TableBin2Factory
{
public:
	static boost::shared_ptr<class TableInterface> CreateTableFloat(const char *filename, unsigned int fileWordSize)
	{
		if(fileWordSize == sizeof(double))
		{
			//cout << "Detected Float64 encoding" << endl;
			boost::shared_ptr<class TableInterface> p(new class TableInterfaceF64);
			p->Open(filename);
			return p;
		}

		if(fileWordSize == sizeof(float))
		{
			//cout << "Detected Float32 encoding" << endl;
			boost::shared_ptr<class TableInterface> p(new class TableInterfaceF32);
			p->Open(filename);
			return p;
		}
		logic_error errObj("Unsupported Word Length Requested"); throw(errObj);
	}

	static boost::shared_ptr<class TableInterface> CreateTableFloat32(const char *filename)
	{
		return CreateTableFloat(filename, 8);
	}
	static boost::shared_ptr<class TableInterface> CreateTableFloat64(const char *filename)
	{
		return CreateTableFloat(filename, 4);
	}

	static boost::shared_ptr<class TableInterface> CreateTableInt(const char *filename, unsigned int fileWordSize)
	{
		#ifdef int64_t
		if(fileWordSize == sizeof(int64_t))
		{
			//cout << "Detected Int32 encoding" << endl;
			boost::shared_ptr<class TableInterface> p(new class TableInterfaceI<int64_t>);
			p->Open(filename);
			return p;
		}
		#endif //int64_t

		if(fileWordSize == sizeof(int32_t))
		{
			//cout << "Detected Int32 encoding" << endl;
			boost::shared_ptr<class TableInterface> p(new class TableInterfaceI32);
			p->Open(filename);
			return p;
		}

		if(fileWordSize == sizeof(int16_t))
		{
			//cout << "Detected Int32 encoding" << endl;
			boost::shared_ptr<class TableInterface> p(new class TableInterfaceI<int16_t>);
			p->Open(filename);
			return p;
		}

		if(fileWordSize == sizeof(int8_t))
		{
			//cout << "Detected Int32 encoding" << endl;
			boost::shared_ptr<class TableInterface> p(new class TableInterfaceI<int8_t>);
			p->Open(filename);
			return p;
		}
	
		logic_error errObj("Unsupported Word Length Requested"); throw(errObj);
	}
	static boost::shared_ptr<class TableInterface> CreateTableInt32(const char *filename)
	{
		return CreateTableInt(filename, 4);
	}
	static boost::shared_ptr<class TableInterface> CreateTableInt16(const char *filename)
	{
		return CreateTableInt(filename, 2);
	}
	static boost::shared_ptr<class TableInterface> CreateTableInt8(const char *filename)
	{
		return CreateTableInt(filename, 1);
	}
	static boost::shared_ptr<class TableInterface> CreateTableInt1(const char *filename)
	{
		//Emulated boolean storage with byte units
		return CreateTableInt(filename, 1);
	}

	static boost::shared_ptr<class TableInterface> CreateTableGeneric(const char *filename, bool isFloat, 
		bool isBool, unsigned int fileWordSize)
	{
		if(isFloat)
			return CreateTableFloat(filename, fileWordSize);
		else
			return CreateTableInt(filename, fileWordSize);
	}

	static boost::shared_ptr<class TableInterface> CreateTableForFile(const char *filename)
	{
		//Detect format of file
		uint32_t format= 0, rows=0, cols=0, fileWordSize=0, fileEncoding=TableBinFile2<float>::Undefined;
		bool bigEndianLocal = htonl(0x01) == 0x01;

		fstream file;
		file.open(filename,ios_base::in | ios_base::binary);
		
		ReadByteIndep (&file,(char *)&format, sizeof(uint32_t), !bigEndianLocal);
		if(file.fail()) {file.clear(); logic_error errObj("Error reading binary table"); throw(errObj);}
		if(format != BIN_TABLE_FORMAT_VERSION)
		{
			logic_error errObj("Unexpected file encoding (wrong version)");
			throw(errObj);			
		}

		ReadByteIndep (&file,(char *)&rows, sizeof(uint32_t), !bigEndianLocal);
		if(file.fail()) {file.clear(); logic_error errObj("Error reading binary table"); throw(errObj);}

		ReadByteIndep (&file,(char *)&cols, sizeof(uint32_t), !bigEndianLocal);
		if(file.fail()) {file.clear(); logic_error errObj("Error reading binary table"); throw(errObj);}

		ReadByteIndep (&file,(char *)&fileWordSize, sizeof(uint32_t), !bigEndianLocal);
		if(file.fail()) {file.clear(); logic_error errObj("Error reading binary table"); throw(errObj);}

		ReadByteIndep (&file,(char *)&fileEncoding, sizeof(uint32_t), !bigEndianLocal);
		if(file.fail()) {file.clear(); logic_error errObj("Error reading binary table"); throw(errObj);}

		//cout << "fileWordSize " << fileWordSize << ", fileEncoding " << fileEncoding << endl;

		if(fileEncoding == TableBinFile2<double>::Float)
		{
			return CreateTableFloat(filename, fileWordSize);
		}

		if(fileEncoding == TableBinFile2<int>::Int)
		{
			return CreateTableInt(filename, fileWordSize);
		}

		logic_error errObj("Unrecognised File Encoding"); throw(errObj);
	}

};

#endif //TABLE_BIN2_FACTORY_H

