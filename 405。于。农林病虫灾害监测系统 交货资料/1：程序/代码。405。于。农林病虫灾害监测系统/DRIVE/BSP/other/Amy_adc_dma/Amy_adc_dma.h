#ifndef __ADC_H
#define	__ADC_H


#include "Amy_sys.h"
//······························································//
/* 
=========================================
说明：结构体成员方法				
=========================================
*/
typedef struct device_adcdma
{  
	void (*adc1Dma1_devInit)(void);
	void (*adcGetNum)(int *a4Num,int *a5Num,int *a6Num,int *a7Num);
	void (*adcCollection)(float *a4,float *a5,float *a6,float *a7);
	u16 (*get_AdcValue_Chanl)(u8 chanl);
}adcdma_dev;




//······························································//
/* 
=========================================
说明：gpio设备的实例化声明		
=========================================
*/
extern struct device_adcdma adcdma_d;





#endif 




