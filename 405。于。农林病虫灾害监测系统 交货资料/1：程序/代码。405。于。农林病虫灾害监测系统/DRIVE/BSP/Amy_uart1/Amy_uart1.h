#ifndef __USART1_H
#define __USART1_H
//······························································//
#include "stdio.h" 
#include <stdarg.h>
#include "Amy_sys.h"
//······························································//



#define UART1_REC_LEN  			250  	/* 定义最大接收字节数 250 */
extern u8  UART1_RX_BUF[UART1_REC_LEN]; /* 接收缓冲,最大USART_REC_LEN个字节.末字节为换行符 */ 
extern u8 UART1_RX_OK;					/* 接收完成标志 */	
extern u8 UART1_RX_OD;					/* 接收到0x0d */	
extern u16 UART1_RX_NUM;				/* 接收到的有效字节数目 */

extern u16 UART1_RX_DATA;		/* 缓冲区接收到的有效字节数目 */



typedef struct device_uart1
{  
	void (*Uart1_devInit)(u32 bound);
	void (*Uart1_state_init)(void);
	void (*Uart1_Send_8)(uint8_t ch);
	void (*Uart1_Send_16)(uint16_t ch);
	void (*UartPrintf_1)(char *fmt,...);
}uart1_dev;
extern struct device_uart1 uart1_d;






//······························································//
#endif


