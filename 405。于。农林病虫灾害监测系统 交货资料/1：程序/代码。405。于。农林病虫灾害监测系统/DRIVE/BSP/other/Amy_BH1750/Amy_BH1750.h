

#ifndef __BH1750_H
#define __BH1750_H

#include "Amy_sys.h"

typedef   unsigned char BYTE;
/********************************************************************************/
#define ADDR 0x23//0100011
#define uchar unsigned char 

#define BHAddWrite     0x46      //从机地址+最后写方向位
#define BHAddRead      0x47      //从机地址+最后读方向位
#define BHPowDown      0x00      //关闭模块
#define BHPowOn        0x01      //打开模块等待测量指令
#define BHReset        0x07      //重置数据寄存器值在PowerOn模式下有效
#define BHModeH1       0x10      //高分辨率 单位1lx 测量时间120ms
#define BHModeH2       0x11      //高分辨率模式2 单位0.5lx 测量时间120ms
#define BHModeL        0x13      //低分辨率 单位4lx 测量时间16ms
#define BHSigModeH     0x20      //一次高分辨率 测量 测量后模块转到 PowerDown模式
#define BHSigModeH2    0x21      //同上类似
#define BHSigModeL     0x23      // 上类似





////IO·½ϲɨփ
//#define SDA_IN()  {GPIOB->CRH&=0xFFFFFF0F;GPIOB->CRH|=4<<4;}
//#define SDA_OUT() {GPIOB->CRH&=0xFFFFFF0F;GPIOB->CRH|=3<<4;}

////IO²ٗ÷º¯ʽ	 
//#define SCL    		PBout(8) //SCL

//#define SDA    		PBout(9) //SDA	 
//#define READ_SDA    PBin(9)  //ʤȫSDA 


//BH1750 功能函数
void BH1750_Config_Init(void);
u16 bh_data_read(void);
void bh_data_send(u8 command);  



//······························································//
#define BHSDA_GPIO_CLK 	    RCC_APB2Periph_GPIOB		/* GPIO端口时钟 */
#define BHSDA_GPIO_PORT    	GPIOB						/* GPIO端口 */
#define BHSDA_GPIO_PIN		GPIO_Pin_7					/* 连接到SCL时钟线的GPIO */

#define BHSCL_GPIO_CLK 	    RCC_APB2Periph_GPIOB		/* GPIO端口时钟 */
#define BHSCL_GPIO_PORT    	GPIOB						/* GPIO端口 */
#define BHSCL_GPIO_PIN		GPIO_Pin_6					/* 连接到SCL时钟线的GPIO */

//······························································//
//#define SDA_IN()  {GPIOB->CRL&=0X0FFFFFFF;GPIOB->CRL|=(u32)8<<28;}       
//#define SDA_OUT() {GPIOB->CRL&=0X0FFFFFFF;GPIOB->CRL|=(u32)3<<28;}

//#define IIC_SDA    PBout(7) //SDA     
//#define READ_SDA   PBin(7)  //输入SDA
//#define SCL    PBout(6) //SCL
//······························································//
/* 
=========================================
说明：结构体成员方法
=========================================
*/
typedef struct device_bh1750
{  
	void (*BH1750_Config_Init)(void);
	u16 (*bh_data_read)(void);
}bh1750_dev;
//······························································//
/* 
=========================================
说明：延时设备的实例化声明	
=========================================
*/
extern struct device_bh1750 bh1750_d;	






#endif
