
#ifndef TABLE_BASE2_H
#define TABLE_BASE2_H

#include <vector>
using namespace std;

template <class A> class TableBase2
{
public:
	TableBase2() {};
	virtual ~TableBase2() {};
	TableBase2(const TableBase2 &a) {TableBase2::operator=(a);};
	virtual TableBase2& operator=(const TableBase2 &a) {return *this;};

	virtual int Open(const char *filename) = 0;
	virtual int Save() {return -1;};
	virtual int SaveAs(const char *filename) {return -1;};

	virtual int NumRows() {return 0;};
	virtual int NumCols() {return 0;};
	virtual void Clear() {};
	virtual int PreallocateSize(unsigned int rows, unsigned int cols) {return -1;};

	virtual int SetRow(unsigned int rowNum, vector<A> &row) {return -1;};
	virtual int SetCol(unsigned int colNum, vector<A> &col) {return -1;};
	virtual int GetRow(unsigned int rowNum, vector<A> &rowOut) = 0;
	virtual int GetCol(unsigned int colNum, vector<A> &colOut) {return -1;};
	virtual int GetVal(unsigned int rowNum, unsigned int colNum, A &out) {return -1;};
};

template <class A> void CopyTable(class TableBase2<A> &dst, class TableBase2<A> &src)
{
	dst.PreallocateSize(src.NumRows(), src.NumCols());
	for(unsigned int i=0;i<src.NumRows();i++)
	{
		vector<A> row;
		src.GetRow(i,row);
		dst.SetRow(i,row);
	}
};

#endif //TABLE_BASE2_H

