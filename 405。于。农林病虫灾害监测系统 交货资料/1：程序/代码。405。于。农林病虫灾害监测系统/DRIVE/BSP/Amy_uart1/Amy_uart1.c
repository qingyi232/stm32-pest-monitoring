#include "./Amy_uart1/Amy_uart1.h"
//······························································//
/* 
=========================================
说明：函数			
=========================================
*/
void Uart1_devInit(u32 bound);
void Uart1_state_init(void);
void Uart1_Send_16(uint16_t ch);
void UartPrintf_1( char *fmt,...);


/*************************************************************************** 
  * @摘 要 ： 
  * @参 数 ：  xxxx            
  * @返回值：  xxxx
  * @人为解释：加入以下代码,支持printf函数,而不需要选择use MicroLIB 
****************************************************************************/
#if 1
/* 宏开关 */
#pragma import(__use_no_semihosting)
/* 标准库需要的支持函数 */
struct __FILE
{
    int handle;

};
 FILE __stdout;
/* 定义_sys_exit()以避免使用半主机模式 */
void _sys_exit(int x)
{
    x = x;
}
/* 重定义fputc函数 */
int fputc(int ch, FILE *f)
{
	/* 循环发送,直到发送完毕(忽略此处错误提示) */
    while((USART1->SR&0X40)==0);
    USART1->DR = (u8) ch;
    return ch;
}
#endif
//······························································//

/* 接收缓冲,最大UART_REC_LEN个字节 */
u8 UART1_RX_BUF[UART1_REC_LEN];     

u8 UART1_RX_OK=0;		/* 接收完成标志 */	
u8 UART1_RX_OD=0;		/* 开始接收标记 */	
u16 UART1_RX_NUM=0;		/* 接收到的有效字节数目 */

u16 UART1_RX_DATA=0;		/* 缓冲区接收到的有效字节数目 */
/*************************************************************************** 
  * @摘 要 ：  uart1初始化	
  * @参 数 ：  bound，波特率            
  * @返回值：  xxxx
  * @人为解释：xxxx
****************************************************************************/
void Uart1_devInit(u32 bound) 
{
    /* 相关结构体定义 */
    GPIO_InitTypeDef 	GPIO_InitStructure;
    USART_InitTypeDef 	USART_InitStructure;
    NVIC_InitTypeDef 	NVIC_InitStructure;
	/* 使能USART1，GPIOA时钟 */
    RCC_APB2PeriphClockCmd(RCC_APB2Periph_USART1, ENABLE);
	RCC_APB2PeriphClockCmd(RCC_APB2Periph_GPIOA, ENABLE);		
    /* GPIO端口设置 */
    GPIO_InitStructure.GPIO_Pin = GPIO_Pin_9; 					/* PA9 */
    GPIO_InitStructure.GPIO_Speed = GPIO_Speed_50MHz;
    GPIO_InitStructure.GPIO_Mode = GPIO_Mode_AF_PP;				/* 复用推挽输出 */
    GPIO_Init(GPIOA, &GPIO_InitStructure);						/* 初始化GPIOA9 */
    GPIO_InitStructure.GPIO_Pin = GPIO_Pin_10;					/* PA10 */
    GPIO_InitStructure.GPIO_Mode = GPIO_Mode_IN_FLOATING;		/* 浮空输入 */
    GPIO_Init(GPIOA, &GPIO_InitStructure);						/* 初始化PA10 */
    /* Usart1 NVIC 配置 */
    NVIC_InitStructure.NVIC_IRQChannel = USART1_IRQn;
    NVIC_InitStructure.NVIC_IRQChannelPreemptionPriority=3 ;	/* 抢占优先级3 */
    NVIC_InitStructure.NVIC_IRQChannelSubPriority = 3;			/* 子优先级3 */
    NVIC_InitStructure.NVIC_IRQChannelCmd = ENABLE;				/* IRQ通道使能 */
    NVIC_Init(&NVIC_InitStructure);								/* 根据指定的参数初始化VIC寄存器 */
    /* USART 初始化设置 */
    USART_InitStructure.USART_BaudRate = bound;												/* 串口波特率 */
    USART_InitStructure.USART_WordLength = USART_WordLength_8b;								/* 字长为8位数据格式 */
    USART_InitStructure.USART_StopBits = USART_StopBits_1;									/* 一个停止位 */
    USART_InitStructure.USART_Parity = USART_Parity_No;										/* 无奇偶校验位 */
    USART_InitStructure.USART_HardwareFlowControl = USART_HardwareFlowControl_None;			/* 无硬件数据流控制 */
    USART_InitStructure.USART_Mode = USART_Mode_Rx | USART_Mode_Tx;							/* 收发模式 */
	/* USART 初始化完成 */
    USART_Init(USART1, &USART_InitStructure); 							/* 初始化串口1 */
    USART_ITConfig(USART1, USART_IT_RXNE, ENABLE);						/* 开启串口接受中断 */
    USART_Cmd(USART1, ENABLE);                    						/* 使能串口1 */
		
}
/*************************************************************************** 
  * @摘 要 ：  串口数据接收初始化	
  * @参 数 ：  xxxx            
  * @返回值：  xxxx
  * @人为解释：xxxx
****************************************************************************/
void Uart1_state_init(void)
{
	UART1_RX_OK=0;							
	UART1_RX_OD=0;
	UART1_RX_NUM=0;
}
/*************************************************************************** 
  * @摘 要 ：  uart1输出字符串	
  * @参 数 ：  字符数组            
  * @返回值：  xxxx
  * @人为解释：UartPrintf_1("按键1--双击\r\n");
****************************************************************************/

void UartPrintf_1( char *fmt,...)
{

	unsigned char UsartPrintfBuf[296];
	va_list ap;
	unsigned char *pStr = UsartPrintfBuf;
	va_start(ap, fmt);
	/* 格式化 */
	vsprintf((char *)UsartPrintfBuf, fmt, ap);							
	va_end(ap);
	
	while(*pStr != 0)
	{
		USART_SendData(USART1, *pStr++);
		while(USART_GetFlagStatus(USART1, USART_FLAG_TC) == RESET);
	}

}
/*************************************************************************** 
  * @摘 要 ：  uart1输出16位数	
  * @参 数 ：  u16            
  * @返回值：  xxxx
  * @人为解释：发送一个16位数
****************************************************************************/
void Uart1_Send_8(uint8_t ch)
{
	ch = ch&0XFF;
	USART_SendData(USART1,ch);	
	while (USART_GetFlagStatus(USART1, USART_FLAG_TXE) == RESET);
}


void Uart1_Send_16(uint16_t ch)
{
	uint8_t temp_h, temp_l;
	
	/* 取出高八位 */
	temp_h = (ch&0XFF00)>>8;
	/* 取出低八位 */
	temp_l = ch&0XFF;
	
	/* 发送高八位 */
	USART_SendData(USART1,temp_h);	
	while (USART_GetFlagStatus(USART1, USART_FLAG_TXE) == RESET);
	
	/* 发送低八位 */
	USART_SendData(USART1,temp_l);	
	while (USART_GetFlagStatus(USART1, USART_FLAG_TXE) == RESET);	
}




struct device_uart1 uart1_d ={Uart1_devInit,Uart1_state_init,Uart1_Send_8,Uart1_Send_16,UartPrintf_1};
//= = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = //  
//= = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = //	
//= = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = //








void USART1_IRQHandler(void)                				
{
	u8 temp;
    if(USART_GetITStatus(USART1, USART_IT_RXNE) != RESET)  
    {
		/* #xxx@ */
		if(USART_GetITStatus(USART1, USART_IT_RXNE) != RESET)
		{
			temp = USART_ReceiveData(USART1);						
			
			if((temp == '#')&&(UART1_RX_OD == 0)&&(UART1_RX_OK == 0))
			{
				UART1_RX_OD = 1;		
			}	
			if(UART1_RX_OD == 1)
			{
				UART1_RX_BUF[UART1_RX_DATA] = temp;
				UART1_RX_DATA++;		
			}else{ 
				
				
			} 
			if(temp == '@') 
			{	
				UART1_RX_OD = 0;//开始接收标记清0
				UART1_RX_OK = 1;//接收完成置1
				UART1_RX_NUM = UART1_RX_DATA;//同步本次接受到的数据长度
				UART1_RX_DATA = 0;
			}			
//			if(UART1_RX_DATA == 6) 
//			{
//				UART1_RX_OD = 0;//开始接收标记清0
//				UART1_RX_OK = 1;//接收完成置1
//				UART1_RX_NUM = UART1_RX_DATA;//同步本次接受到的数据长度
//				UART1_RX_DATA = 0;
//			}		
		}			
    }
}

