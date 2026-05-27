#include "./Amy_indkey/Amy_indkey.h" 
#include "./Amy_delay/Amy_delay.h"
//······························································//
/* 
=========================================
说明：函数	
=========================================
*/
void Key_devInit(void);
u8 Key_Scan(u8 mode);

#define KEY_DELAY_TIME	 	 delay_d.delay_ms(5);
/*************************************************************************** 
  * @摘 要 ： 相关设备的实例化
****************************************************************************/
struct device_key key_d ={Key_devInit,Key_Scan};
/*************************************************************************** 
  * @摘 要 ：   按键初始化
  * @参 数 ：   xxxx            
  * @返回值：   xxxx
  * @人为解释： xxxx
****************************************************************************/
void Key_devInit(void)
{
	#if KEY1	
	gpio_Init(KEY1_GPIO_CLK, KEY1_GPIO_PORT, KEY1_GPIO_PIN, GPIO_Mode_IPU);
	#endif
	#if KEY2	
	gpio_Init(KEY2_GPIO_CLK, KEY2_GPIO_PORT, KEY2_GPIO_PIN, GPIO_Mode_IPU);
	#endif
	#if KEY3	
	gpio_Init(KEY3_GPIO_CLK, KEY3_GPIO_PORT, KEY3_GPIO_PIN, GPIO_Mode_IPU);
	#endif
	#if KEY4	
	gpio_Init(KEY4_GPIO_CLK, KEY4_GPIO_PORT, KEY4_GPIO_PIN, GPIO_Mode_IPU);
	#endif
	#if KEY5	
	gpio_Init(KEY5_GPIO_CLK, KEY5_GPIO_PORT, KEY5_GPIO_PIN, GPIO_Mode_IPU);
	#endif
	#if KEY6	
	gpio_Init(KEY6_GPIO_CLK, KEY6_GPIO_PORT, KEY6_GPIO_PIN, GPIO_Mode_IPU);
	#endif
	#if KEY7	
	gpio_Init(KEY7_GPIO_CLK, KEY7_GPIO_PORT, KEY7_GPIO_PIN, GPIO_Mode_IPU);
	#endif
	#if KEY8	
	gpio_Init(KEY8_GPIO_CLK, KEY8_GPIO_PORT, KEY8_GPIO_PIN, GPIO_Mode_IPU);
	#endif
}
/*************************************************************************** 
  * @摘 要 ：   按键处理函数，返回按键值
  * @参 数 ：   mode:0,不支持连续按;1,支持连续按            
  * @返回值：   判断结果
  * @人为解释： 注意此函数有响应优先级,KEY1>KEY2>KEY2>KEYuser 
****************************************************************************/
u8 Key_Scan(u8 mode)
{	 
	static u8 key_up=1;			/* 按键按松开标志 */
	if(mode == 1)
	{
		key_up=1;				/* 支持连按 */	
	}	  
	if(key_up && (
		#if KEY1
		(KEY1_S==KEY_ON_STATE) ||
		#endif
		#if KEY2	
		(KEY2_S==KEY_ON_STATE) ||
		#endif	
		#if KEY3
		(KEY3_S==KEY_ON_STATE) || 
		#endif
		#if KEY4
		(KEY4_S==KEY_ON_STATE) ||
		#endif
		#if KEY5
		(KEY5_S==KEY_ON_STATE) ||
		#endif	
		#if KEY6
		(KEY6_S==KEY_ON_STATE) ||
		#endif	
		#if KEY7
		(KEY7_S==KEY_ON_STATE) ||
		#endif	
		#if KEY8
		(KEY8_S==KEY_ON_STATE) ||
		#endif			
		/* 辅助变量 */
		0
	))
	{
		key_up=0;
		KEY_DELAY_TIME;			/* 去抖动 */
		
		#if KEY1		
		if(KEY1_S==KEY_ON_STATE)			return KEY1_PRES;
		#endif
		#if KEY2
		else if(KEY2_S==KEY_ON_STATE)		return KEY2_PRES;
		#endif
		#if KEY3
		else if(KEY3_S==KEY_ON_STATE)		return KEY3_PRES;
		#endif
		#if KEY4
		else if(KEY4_S==KEY_ON_STATE)		return KEY4_PRES;
		#endif
		#if KEY5
		else if(KEY5_S==KEY_ON_STATE)		return KEY5_PRES;
		#endif
		#if KEY6
		else if(KEY6_S==KEY_ON_STATE)		return KEY6_PRES;
		#endif
		#if KEY7
		else if(KEY7_S==KEY_ON_STATE)		return KEY7_PRES;
		#endif
		#if KEY8
		else if(KEY8_S==KEY_ON_STATE)		return KEY8_PRES;
		#endif
	}
	else if(
		#if KEY1
		(KEY1_S==KEY_OFF_STATE) && 
		#endif
		#if KEY2
		(KEY2_S==KEY_OFF_STATE) && 
		#endif
		#if KEY3
		(KEY3_S==KEY_OFF_STATE) &&
		#endif
		#if KEY4
		(KEY4_S==KEY_OFF_STATE) &&
		#endif
		#if KEY5
		(KEY5_S==KEY_OFF_STATE) &&
		#endif
		#if KEY6	
		(KEY6_S==KEY_OFF_STATE) &&
		#endif
		#if KEY7
		(KEY7_S==KEY_OFF_STATE) &&
		#endif
		#if KEY8	
		(KEY8_S==KEY_OFF_STATE) &&
		#endif	
		/* 辅助变量 */
		1
	)
	{
		key_up=1; 	
	}    
 	return 0;			/* 返回无按键按下状态 */ 
}



