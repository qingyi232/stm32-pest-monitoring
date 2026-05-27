#ifndef __Amy_OLED_H
#define __Amy_OLED_H 	
//¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤//
#include "Amy_sys.h"




//¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤//
#define 	OLED_0806CLACK 		1
#define 	OLED_1608CLACK 		1
#define 	OLED_1206CLACK 		0
#define 	OLED_2412CLACK 		0
/* ºº×Ö×Ö¿â */
#define 	OLED_16HzCLACK 		1
#define 	OLED_24HzCLACK 		0
#define 	OLED_32HzCLACK 		0
#define 	OLED_64HzCLACK 		0

//¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤//





/* ºê¶¨Òå */
#define OLED_CMD  0	/* Ð´ÃüÁî */
#define OLED_DATA 1	/* Ð´Êý¾Ý */
extern u8 OLED_GRAM[144][8];

void OLED_WR_Byte(u8 dat,u8 mode);

/* ³£ÓÃº¯Êý */
void OLED_ColorTurn(u8 i);
void OLED_DisplayTurn(u8 i);
void OLED_devInit(void); 
void OLED_DisPlay_On(void); 
void OLED_DisPlay_Off(void); 
void OLED_Refresh(void); 
void OLED_Clear(void); 
void OLED_ShowString(u8 x,u8 y,u8 *chr,u8 size1,u8 mode); 
void OLED_ShowChinese(u8 x,u8 y,u8 num,u8 size1,u8 mode); 
void OLED_ShowPicture(u8 x,u8 y,u8 sizex,u8 sizey,u8 BMP[],u8 mode); 
void OLED_ScrollDisplay(u8 num,u8 space,u8 mode); 
/* ²»³£ÓÃº¯Êý */
u32 OLED_Pow(u8 m,u8 n); 
void OLED_DrawPoint(u8 x,u8 y,u8 t); 
void OLED_DrawLine(u8 x1,u8 y1,u8 x2,u8 y2,u8 mode); 
void OLED_DrawCircle(u8 x,u8 y,u8 r); 
void OLED_ShowChar(u8 x,u8 y,u8 chr,u8 size1,u8 mode); 
void OLED_ShowNum(u8 x,u8 y,u32 num,u8 len,u8 size1,u8 mode); 



//¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤//
/* 
=========================================
ËµÃ÷£º½á¹¹Ìå³ÉÔ±·½·¨				
=========================================
*/
typedef struct device_oled096
{  
	void (*OLED_ColorTurn)(u8 i);
	void (*OLED_DisplayTurn)(u8 i);
	void (*OLED_devInit)(void); 
	void (*OLED_DisPlay_On)(void); 
	void (*OLED_DisPlay_Off)(void); 
	void (*OLED_Refresh)(void); 
	void (*OLED_Clear)(void); 
	void (*OLED_ShowString)(u8 x,u8 y,u8 *chr,u8 size1,u8 mode); 
	void (*OLED_ShowChinese)(u8 x,u8 y,u8 num,u8 size1,u8 mode); 
	void (*OLED_ShowPicture)(u8 x,u8 y,u8 sizex,u8 sizey,u8 BMP[],u8 mode); 
	void (*OLED_ScrollDisplay)(u8 num,u8 space,u8 mode); 
}oled096_dev;
//¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤//
/* 
=========================================
ËµÃ÷£ºoled096Éè±¸µÄÊµÀý»¯ÉùÃ÷		
=========================================
*/
extern struct device_oled096 oled096_d;

//¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤¡¤//
#endif




