#ifndef __Amy_MY_IIC_H
#define __Amy_MY_IIC_H 	
//，，，，，，，，，，，，，，，，，，，，，，，，，，，，，，，，，，，，，，，，，，，，，，，，，，，，，，，，，，，，，，//
#include "Amy_sys.h"



#define RCC_MY_IIC                RCC_APB2Periph_GPIOB
#define PORT_MY_IIC               GPIOB

#define GPIO_MY_SCL                 GPIO_Pin_8
#define GPIO_MY_SDA                 GPIO_Pin_9

/********************************************************************************//********************************************************************************/
// SDA_貧性補秘庁塀
#define SDA_IN()         {      GPIO_InitTypeDef  GPIO_InitStructure;\
                                GPIO_InitStructure.GPIO_Pin = GPIO_MY_SDA;\
                                GPIO_InitStructure.GPIO_Mode = GPIO_Mode_IPU;\
                                GPIO_Init(PORT_MY_IIC, &GPIO_InitStructure);\
                         }


// SDA_蝕息補竃
#define SDA_OUT()         {     GPIO_InitTypeDef  GPIO_InitStructure;\
                                GPIO_InitStructure.GPIO_Pin = GPIO_MY_SDA;\
                                GPIO_InitStructure.GPIO_Mode = GPIO_Mode_Out_OD;\
                                GPIO_InitStructure.GPIO_Speed = GPIO_Speed_50MHz;\
                                GPIO_Init(PORT_MY_IIC, &GPIO_InitStructure);\
                         }

#define MY_SCL(BIT)          GPIO_WriteBit(PORT_MY_IIC, GPIO_MY_SCL, BIT?Bit_SET:Bit_RESET)
#define MY_SDA(BIT)          GPIO_WriteBit(PORT_MY_IIC, GPIO_MY_SDA, BIT?Bit_SET:Bit_RESET)
#define MY_SDA_GET()         GPIO_ReadInputDataBit(PORT_MY_IIC, GPIO_MY_SDA)						 

/********************************************************************************//********************************************************************************/						 
	

void MY_IIC_GPIO_INIT(void);

void MY_IIC_Start(void);
void MY_IIC_Stop(void);

void MY_IIC_Write(uint8_t data);
uint8_t MY_IIC_Read(void);
						 
void MY_IIC_Send_Ack(uint8_t ack);
uint8_t MY_IIC_Wait_Ack(void);
						 

#endif




