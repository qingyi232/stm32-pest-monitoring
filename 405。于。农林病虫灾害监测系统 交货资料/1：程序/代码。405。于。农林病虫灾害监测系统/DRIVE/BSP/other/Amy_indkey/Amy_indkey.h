#ifndef __indKEY_H
#define	__indKEY_H
//······························································//
#include "Amy_sys.h"
//······························································//

#define KEY1	 	 1
#define KEY2		 1
#define KEY3		 1
#define KEY4		 1
#define KEY5		 0
#define KEY6	 	 0
#define KEY7		 0
#define KEY8	 	 0

#if KEY1
#define    KEY1_PRES 		 1	
#define    KEY1_GPIO_CLK     RCC_APB2Periph_GPIOB
#define    KEY1_GPIO_PORT    GPIOB			   
#define    KEY1_GPIO_PIN	 GPIO_Pin_11
#define    KEY1_S 			 GPIO_ReadInputDataBit(KEY1_GPIO_PORT,KEY1_GPIO_PIN) 
#endif

#if KEY2
#define    KEY2_PRES 		 2
#define    KEY2_GPIO_CLK     RCC_APB2Periph_GPIOB
#define    KEY2_GPIO_PORT    GPIOB		   
#define    KEY2_GPIO_PIN	 GPIO_Pin_10
#define    KEY2_S 	         GPIO_ReadInputDataBit(KEY2_GPIO_PORT,KEY2_GPIO_PIN)
#endif

#if KEY3
#define    KEY3_PRES 		 3	
#define    KEY3_GPIO_CLK     RCC_APB2Periph_GPIOB
#define    KEY3_GPIO_PORT    GPIOB		   
#define    KEY3_GPIO_PIN	 GPIO_Pin_1
#define    KEY3_S 	         GPIO_ReadInputDataBit(KEY3_GPIO_PORT,KEY3_GPIO_PIN) 
#endif

#if KEY4
#define    KEY4_PRES 		 4	
#define    KEY4_GPIO_CLK     RCC_APB2Periph_GPIOB
#define    KEY4_GPIO_PORT    GPIOB		   
#define    KEY4_GPIO_PIN	 GPIO_Pin_0
#define    KEY4_S 			 GPIO_ReadInputDataBit(KEY4_GPIO_PORT,KEY4_GPIO_PIN) 
#endif

#if KEY5
#define    KEY5_PRES 		 5	
#define    KEY5_GPIO_CLK     RCC_APB2Periph_GPIOB
#define    KEY5_GPIO_PORT    GPIOB		   
#define    KEY5_GPIO_PIN	 GPIO_Pin_5
#define    KEY5_S 			 GPIO_ReadInputDataBit(KEY5_GPIO_PORT,KEY5_GPIO_PIN)
#endif

#if KEY6
#define    KEY6_PRES 		 6	
#define    KEY6_GPIO_CLK     RCC_APB2Periph_GPIOB
#define    KEY6_GPIO_PORT    GPIOB		   
#define    KEY6_GPIO_PIN	 GPIO_Pin_5
#define    KEY6_S 			 GPIO_ReadInputDataBit(KEY6_GPIO_PORT,KEY6_GPIO_PIN)
#endif

#if KEY7
#define    KEY7_PRES 		 7	
#define    KEY7_GPIO_CLK     RCC_APB2Periph_GPIOB
#define    KEY7_GPIO_PORT    GPIOB		   
#define    KEY7_GPIO_PIN	 GPIO_Pin_5
#define    KEY7_S 			 GPIO_ReadInputDataBit(KEY7_GPIO_PORT,KEY7_GPIO_PIN)
#endif

#if KEY8
#define    KEY8_PRES 		 8	
#define    KEY8_GPIO_CLK     RCC_APB2Periph_GPIOB
#define    KEY8_GPIO_PORT    GPIOB		   
#define    KEY8_GPIO_PIN	 GPIO_Pin_5
#define    KEY8_S 			 GPIO_ReadInputDataBit(KEY8_GPIO_PORT,KEY8_GPIO_PIN)
#endif
//······························································//

  	
#define KEY_ON_STATE  		0
#define KEY_OFF_STATE  		1
//······························································//

typedef struct device_key
{  
	void (*Key_devInit)(void);
	u8 (*Key_Scan)(u8 mode);
}key_dev;
//······························································//

extern struct device_key key_d;
#endif /* __KEY_H */

