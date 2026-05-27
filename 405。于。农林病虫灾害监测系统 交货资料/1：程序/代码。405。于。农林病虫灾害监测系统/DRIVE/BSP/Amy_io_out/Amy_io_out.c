#include "./Amy_io_out/Amy_io_out.h"



/* 函数声明 */
void io_DevInit(void);


void io_DevInit(void)
{	
	#if DEV_TEST	
	gpio_Init(DEV_TEST_CLK, DEV_TEST_PORT, DEV_TEST_PIN, GPIO_Mode_Out_PP);
	DEV_TEST_OFF;
	#endif
/********************************************************************************/
	#if DEV_1	
	gpio_Init(DEV_1_CLK, DEV_1_PORT, DEV_1_PIN, GPIO_Mode_Out_PP);
	DEV_1_OFF;
	#endif
	
	#if DEV_2	
	gpio_Init(DEV_2_CLK, DEV_2_PORT, DEV_2_PIN, GPIO_Mode_Out_PP);
	DEV_2_OFF;
	#endif
	
	#if DEV_3
	gpio_Init(DEV_3_CLK, DEV_3_PORT, DEV_3_PIN, GPIO_Mode_Out_PP);
	DEV_3_OFF;
	#endif
	
	#if DEV_4	
	gpio_Init(DEV_4_CLK, DEV_4_PORT, DEV_4_PIN, GPIO_Mode_Out_PP);
	DEV_4_OFF;
	#endif
	
	#if DEV_5	
	gpio_Init(DEV_5_CLK, DEV_5_PORT, DEV_5_PIN, GPIO_Mode_Out_PP);
	DEV_5_OFF;
	#endif
	
	#if DEV_6
	gpio_Init(DEV_6_CLK, DEV_6_PORT, DEV_6_PIN, GPIO_Mode_Out_PP);
	DEV_6_OFF;
	#endif
	
	#if DEV_7	
	gpio_Init(DEV_7_CLK, DEV_7_PORT, DEV_7_PIN, GPIO_Mode_Out_PP);
	DEV_7_OFF;
	#endif
	
	#if DEV_8	
	gpio_Init(DEV_8_CLK, DEV_8_PORT, DEV_8_PIN, GPIO_Mode_Out_PP);
	DEV_8_OFF;
	#endif
/********************************************************************************/

}



struct device_io io_d ={io_DevInit};




