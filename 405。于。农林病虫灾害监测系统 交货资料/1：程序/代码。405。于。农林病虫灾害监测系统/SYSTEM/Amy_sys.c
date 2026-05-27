#include "Amy_sys.h"

//······························································//
//THUMB指令不支持汇编内联
//采用如下方法实现执行汇编指令WFI  
void WFI_SET(void)
{
	__ASM volatile("wfi");		  
}


//······························································//
//关闭所有中断
void INTX_DISABLE(void)
{		  
	__ASM volatile("cpsid i");
}


//······························································//
//开启所有中断
void INTX_ENABLE(void)
{
	__ASM volatile("cpsie i");		  
}


//······························································//
//设置栈顶地址
//addr:栈顶地址（注意，请忽略此处错误提示，KEIL的自身编码问题）
__asm void MSR_MSP(u32 addr) 
{
    MSR MSP, r0 			//set Main Stack value
    BX r14
}
//······························································//
void gpio_Init(
	uint32_t GPIO_CLK,	
	GPIO_TypeDef* GPIO_PORT,
	uint16_t Pin,
	GPIOMode_TypeDef Mode
)
{	
    /* 定义io结构体 */
	GPIO_InitTypeDef GPIO_InitStructure;
	
	/* 初始化化时钟 */
	RCC_APB2PeriphClockCmd(GPIO_CLK ,ENABLE);
	/* 端口模式配置 */
	GPIO_InitStructure.GPIO_Speed = GPIO_Speed_50MHz;
	GPIO_InitStructure.GPIO_Mode = Mode; 
	/* 相关端口引脚初始化 */
	GPIO_InitStructure.GPIO_Pin = Pin;
	GPIO_Init(GPIO_PORT, &GPIO_InitStructure);	
		
}
