#include "./Amy_BH1750/Amy_BH1750.h"
#include "./Amy_delay/Amy_delay.h"


#include "./Amy_MY_IIC/Amy_MY_IIC.h"





/*************************************************************************** 
  * @摘 要 ： 相关设备的实例化
****************************************************************************/
struct device_bh1750 bh1750_d ={BH1750_Config_Init,bh_data_read};


/********************************************************************************/
//void MY_IIC_GPIO_INIT(void);

//void MY_IIC_Start(void);
//void MY_IIC_Stop(void);

//void MY_IIC_Write(uint8_t data);
//uint8_t MY_IIC_Read(void);
//						 
//void MY_IIC_Send_Ack(uint8_t ack);
//uint8_t MY_IIC_Wait_Ack(void);
//				
//void MY_IIC_Ack(void);						 
//void MY_IIC_NAck(void);

//产生ACK应答
void MY_IIC_Ack(void)
{
	MY_SCL(0);
	SDA_OUT();     //sda线输出
	MY_SDA(0);
	delay_d.delay_us(2); 		  
	MY_SCL(1);
	delay_d.delay_us(2);
	MY_SCL(0);
}
//不产生ACK应答		    
void MY_IIC_NAck(void)
{
  	MY_SCL(0);
	SDA_OUT();     //sda线输出
	MY_SDA(1);
	delay_d.delay_us(2); 
	MY_SCL(1);
	delay_d.delay_us(2);
	MY_SCL(0);
}
//······························································//
void Single_Write_BH1750(uchar REG_Address)
{
   MY_IIC_Start();                  //起始信号
   MY_IIC_Write(BHAddWrite);   //发送设备地址+写信号
   MY_IIC_Write(REG_Address);    //内部寄存器地址，
   MY_IIC_Stop();                   //发送停止信号
}

void BH1750_GPIO_Init(void)       //BH1750 GPIO的初始化
{
	MY_IIC_GPIO_INIT();   
}

void BH1750_Config_Init(void)              //BH1750配置初始化
{
    BH1750_GPIO_Init();            //GPIO引脚配置
    Single_Write_BH1750(0x01);    //是一个信号，打开设备的信号 我的理解，，没看原理
	
	bh_data_send(BHPowOn);   //打开模块等待测量命令
    bh_data_send(BHReset);     //重置数据寄存器值在PowerOn模式下有效
    bh_data_send(BHModeL);      //低分辨率 单位4lx  测量时间16ms 

}

void bh_data_send(u8 command)           
{
    do{
    MY_IIC_Start();                      //iic起始信号
    MY_IIC_Write(BHAddWrite);       //发送器件地址
    }while(MY_IIC_Wait_Ack());           //等待从机应答
    MY_IIC_Write(command);          //发送指令
    MY_IIC_Wait_Ack();                   //等待从机应答
    MY_IIC_Stop();                       //iic停止信号
}

u16 bh_data_read(void)
{
    u16 buf;
    MY_IIC_Start();                       //iic起始信号
    MY_IIC_Write(BHAddRead);         //发送器件地址+读标志位
    MY_IIC_Wait_Ack();                     //等待从机应答
    //buf=RcvByte(1);              //读取数据
	
	buf=MY_IIC_Read();              //读取数据
	MY_IIC_Ack();
	
	
    buf=buf<<8;                        //读取并保存高八位数据
	
    buf+=0x00ff&MY_IIC_Read();      //读取并保存低八位数据
	MY_IIC_NAck();
	
	
    MY_IIC_Stop();                        //发送停止信号 
    return buf; 
}

