#ifndef __Amy_io_out_H_
#define __Amy_io_out_H_
//······························································//
#include "Amy_sys.h"
//······························································//


#define DEV_TEST	 	1
/********************************************************************************/
#define DEV_1	 	 	1
#define DEV_2		 	0
#define DEV_3		 	0
#define DEV_4		 	0
#define DEV_5		 	0
#define DEV_6	 	 	0
#define DEV_7	 	 	0
#define DEV_8	 	 	0



/* 设备TEST： */
#if DEV_TEST
#define DEV_TEST_CLK 	    	RCC_APB2Periph_GPIOC		
#define DEV_TEST_PORT    		GPIOC						
#define DEV_TEST_PIN			GPIO_Pin_13

#define DEV_TEST_TOGGLE		    digitalToggle(DEV_TEST_PORT,DEV_TEST_PIN)
#define DEV_TEST_OFF		    digitalHi(DEV_TEST_PORT,DEV_TEST_PIN)
#define DEV_TEST_ON			    digitalLo(DEV_TEST_PORT,DEV_TEST_PIN)
#endif

//= = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = =  //

/* 设备1： */
#if DEV_1
#define DEV_1_CLK 	    	RCC_APB2Periph_GPIOC		
#define DEV_1_PORT    		GPIOC						
#define DEV_1_PIN			GPIO_Pin_14

#define DEV_1_TOGGLE		digitalToggle(DEV_1_PORT,DEV_1_PIN)
#define DEV_1_OFF		    digitalHi(DEV_1_PORT,DEV_1_PIN)
#define DEV_1_ON			digitalLo(DEV_1_PORT,DEV_1_PIN)
#endif

/* 设备2： */
#if DEV_2
#define DEV_2_CLK 	    	RCC_APB2Periph_GPIOC		
#define DEV_2_PORT    		GPIOC						
#define DEV_2_PIN			GPIO_Pin_15

#define DEV_2_TOGGLE		digitalToggle(DEV_2_PORT,DEV_2_PIN)
#define DEV_2_OFF		    digitalHi(DEV_2_PORT,DEV_2_PIN)
#define DEV_2_ON			digitalLo(DEV_2_PORT,DEV_2_PIN)
#endif

/* 设备3： */
#if DEV_3
#define DEV_3_CLK 	    	RCC_APB2Periph_GPIOC		
#define DEV_3_PORT    		GPIOC						
#define DEV_3_PIN			GPIO_Pin_13

#define DEV_3_TOGGLE		digitalToggle(DEV_3_PORT,DEV_3_PIN)
#define DEV_3_OFF		    digitalHi(DEV_3_PORT,DEV_3_PIN)
#define DEV_3_ON			digitalLo(DEV_3_PORT,DEV_3_PIN)
#endif

/* 设备4： */
#if DEV_4
#define DEV_4_CLK 	    	RCC_APB2Periph_GPIOC		
#define DEV_4_PORT    		GPIOC						
#define DEV_4_PIN			GPIO_Pin_13

#define DEV_4_TOGGLE		digitalToggle(DEV_4_PORT,DEV_4_PIN)
#define DEV_4_OFF		    digitalHi(DEV_4_PORT,DEV_4_PIN)
#define DEV_4_ON			digitalLo(DEV_4_PORT,DEV_4_PIN)
#endif

/* 设备5： */
#if DEV_5
#define DEV_5_CLK 	    	RCC_APB2Periph_GPIOC		
#define DEV_5_PORT    		GPIOC						
#define DEV_5_PIN			GPIO_Pin_13

#define DEV_5_TOGGLE		digitalToggle(DEV_5_PORT,DEV_5_PIN)
#define DEV_5_OFF		    digitalHi(DEV_5_PORT,DEV_5_PIN)
#define DEV_5_ON			digitalLo(DEV_5_PORT,DEV_5_PIN)
#endif

/* 设备6： */
#if DEV_6
#define DEV_6_CLK 	    	RCC_APB2Periph_GPIOC		
#define DEV_6_PORT    		GPIOC						
#define DEV_6_PIN			GPIO_Pin_13

#define DEV_6_TOGGLE		digitalToggle(DEV_6_PORT,DEV_6_PIN)
#define DEV_6_OFF		    digitalHi(DEV_6_PORT,DEV_6_PIN)
#define DEV_6_ON			digitalLo(DEV_6_PORT,DEV_6_PIN)
#endif

/* 设备7： */
#if DEV_7
#define DEV_7_CLK 	    	RCC_APB2Periph_GPIOC		
#define DEV_7_PORT    		GPIOC						
#define DEV_7_PIN			GPIO_Pin_13

#define DEV_7_TOGGLE		digitalToggle(DEV_7_PORT,DEV_7_PIN)
#define DEV_7_OFF		    digitalHi(DEV_7_PORT,DEV_7_PIN)
#define DEV_7_ON			digitalLo(DEV_7_PORT,DEV_7_PIN)
#endif

/* 设备8： */
#if DEV_8
#define DEV_8_CLK 	    	RCC_APB2Periph_GPIOC		
#define DEV_8_PORT    		GPIOC						
#define DEV_8_PIN			GPIO_Pin_13

#define DEV_8_TOGGLE		digitalToggle(DEV_8_PORT,DEV_8_PIN)
#define DEV_8_OFF		    digitalHi(DEV_8_PORT,DEV_8_PIN)
#define DEV_8_ON			digitalLo(DEV_8_PORT,DEV_8_PIN)
#endif













//= = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = =  //
typedef struct device_io
{  
	void (*io_DevInit)(void);
}io_dev;
extern struct device_io io_d;




#endif


