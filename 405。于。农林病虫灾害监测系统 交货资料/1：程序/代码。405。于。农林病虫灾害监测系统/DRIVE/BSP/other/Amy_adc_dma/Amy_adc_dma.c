#include "./Amy_adc_dma/Amy_adc_dma.h"
//······························································//
/* 
=========================================
说明：	ADC1输入通道（引脚）配置	
=========================================
*/
#define    ADC_APBxClock_FUN             RCC_APB2PeriphClockCmd
#define    ADC_CLK                       RCC_APB2Periph_ADC1
//······························································//
/* 
=========================================
说明：	转换通道个数	
=========================================
*/
#define    NOFCHANEL					 4
#define    ADC_CHANNEL0                  ADC_Channel_0
#define    ADC_CHANNEL1                  ADC_Channel_1
#define    ADC_CHANNEL8                  ADC_Channel_8
#define    ADC_CHANNEL9                  ADC_Channel_9
//······························································//
/* 
=========================================
说明：	ADC1 对应 DMA1通道1，ADC3对应DMA2通道5，ADC2没有DMA功能	
=========================================
*/
#define    ADC_x                         ADC1
/* 通道1 */
#define    ADC_DMA_CHANNEL               DMA1_Channel1
#define    ADC_DMA_CLK                   RCC_AHBPeriph_DMA1
//······························································//
static void ADCx_GPIO_Config(void);
static void ADCx_Mode_Config(void);
/*  */
void adc1Dma1_devInit(void);
void  adcGetNum(int *a4Num,int *a5Num,int *a6Num,int *a7Num);
void  adcCollection(float *a4,float *a5,float *a6,float *a7);
void  adcGetNum_P(u8 D,int *Num);
u16 get_AdcValue_Chanl(u8 chanl);
//······························································//
__IO uint16_t ADC_ConvertedValue[NOFCHANEL]={0,0,0,0};
//······························································//
/*************************************************************************** 
  * @摘 要 ： 相关设备的实例化
****************************************************************************/
struct device_adcdma adcdma_d ={adc1Dma1_devInit,adcGetNum,adcCollection,get_AdcValue_Chanl};

/*************************************************************************** 
  * @摘 要 ： 
  * @参 数 ：  xxxx            
  * @返回值：  xxxx
  * @人为解释： 
****************************************************************************/
static void ADCx_GPIO_Config(void)
{
	GPIO_InitTypeDef GPIO_InitStructure;
	
	/* 配置端口模式 */
	GPIO_InitStructure.GPIO_Mode = GPIO_Mode_AIN;
	/* 打开 ADC IO端口时钟 */
	RCC_APB2PeriphClockCmd(RCC_APB2Periph_GPIOA, ENABLE);	
	/* 配置 ADC IO 引脚模式，初始化 ADC IO */
	GPIO_InitStructure.GPIO_Pin = GPIO_Pin_0;	
	GPIO_Init(GPIOA, &GPIO_InitStructure);	
	GPIO_InitStructure.GPIO_Pin = GPIO_Pin_1;	
	GPIO_Init(GPIOA, &GPIO_InitStructure);	
	
	
	RCC_APB2PeriphClockCmd(RCC_APB2Periph_GPIOB, ENABLE);
	GPIO_InitStructure.GPIO_Pin = GPIO_Pin_0;	
	GPIO_Init(GPIOB, &GPIO_InitStructure);	
	GPIO_InitStructure.GPIO_Pin = GPIO_Pin_1;	
	GPIO_Init(GPIOB, &GPIO_InitStructure);	
}
/*************************************************************************** 
  * @摘 要 ：  配置ADC工作模式
  * @参 数 ：  xxxx            
  * @返回值：  xxxx
  * @人为解释： 
****************************************************************************/
static void ADCx_Mode_Config(void)
{
	DMA_InitTypeDef DMA_InitStructure;
	ADC_InitTypeDef ADC_InitStructure;	
	// 打开DMA时钟
	RCC_AHBPeriphClockCmd(ADC_DMA_CLK, ENABLE);
	// 打开ADC时钟
	ADC_APBxClock_FUN ( ADC_CLK, ENABLE );	
	// 复位DMA控制器
	DMA_DeInit(ADC_DMA_CHANNEL);	
	// 配置 DMA 初始化结构体
	// 外设基址为：ADC 数据寄存器地址
	DMA_InitStructure.DMA_PeripheralBaseAddr = ( u32 ) ( & ( ADC_x->DR ) );	
	// 存储器地址
	DMA_InitStructure.DMA_MemoryBaseAddr = (u32)ADC_ConvertedValue;	
	// 数据源来自外设
	DMA_InitStructure.DMA_DIR = DMA_DIR_PeripheralSRC;	
	// 缓冲区大小，应该等于数据目的地的大小
	DMA_InitStructure.DMA_BufferSize = NOFCHANEL;	
	// 外设寄存器只有一个，地址不用递增
	DMA_InitStructure.DMA_PeripheralInc = DMA_PeripheralInc_Disable;
	// 存储器地址递增
	DMA_InitStructure.DMA_MemoryInc = DMA_MemoryInc_Enable; 	
	// 外设数据大小为半字，即两个字节
	DMA_InitStructure.DMA_PeripheralDataSize = DMA_PeripheralDataSize_HalfWord;	
	// 内存数据大小也为半字，跟外设数据大小相同
	DMA_InitStructure.DMA_MemoryDataSize = DMA_MemoryDataSize_HalfWord;	
	// 循环传输模式
	DMA_InitStructure.DMA_Mode = DMA_Mode_Circular;	
	// DMA 传输通道优先级为高，当使用一个DMA通道时，优先级设置不影响
	DMA_InitStructure.DMA_Priority = DMA_Priority_High;	
	// 禁止存储器到存储器模式，因为是从外设到存储器
	DMA_InitStructure.DMA_M2M = DMA_M2M_Disable;
	// 初始化DMA
	DMA_Init(ADC_DMA_CHANNEL, &DMA_InitStructure);	
	// 使能 DMA 通道
	DMA_Cmd(ADC_DMA_CHANNEL , ENABLE);	
	// ADC 模式配置
	// 只使用一个ADC，属于单模式
	ADC_InitStructure.ADC_Mode = ADC_Mode_Independent;	
	// 扫描模式
	ADC_InitStructure.ADC_ScanConvMode = ENABLE ; 
	// 连续转换模式
	ADC_InitStructure.ADC_ContinuousConvMode = ENABLE;
	// 不用外部触发转换，软件开启即可
	ADC_InitStructure.ADC_ExternalTrigConv = ADC_ExternalTrigConv_None;
	// 转换结果右对齐
	ADC_InitStructure.ADC_DataAlign = ADC_DataAlign_Right;	
	// 转换通道个数
	ADC_InitStructure.ADC_NbrOfChannel = NOFCHANEL;			
	// 初始化ADC
	ADC_Init(ADC_x, &ADC_InitStructure);	
	// 配置ADC时钟Ｎ狿CLK2的8分频，即9MHz
	RCC_ADCCLKConfig(RCC_PCLK2_Div8); 	
	// 配置ADC 通道的转换顺序和采样时间
	ADC_RegularChannelConfig(ADC_x, ADC_CHANNEL0, 1, ADC_SampleTime_55Cycles5);
	ADC_RegularChannelConfig(ADC_x, ADC_CHANNEL1, 2, ADC_SampleTime_55Cycles5);
	ADC_RegularChannelConfig(ADC_x, ADC_CHANNEL8, 3, ADC_SampleTime_55Cycles5);
	ADC_RegularChannelConfig(ADC_x, ADC_CHANNEL9, 4, ADC_SampleTime_55Cycles5);
	// 使能ADC DMA 请求
	ADC_DMACmd(ADC_x, ENABLE);	
	// 开启ADC ，并开始转换
	ADC_Cmd(ADC_x, ENABLE);	
	// 初始化ADC 校准寄存器  
	ADC_ResetCalibration(ADC_x);
	// 等待校准寄存器初始化完成
	while(ADC_GetResetCalibrationStatus(ADC_x));	
	// ADC开始校准
	ADC_StartCalibration(ADC_x);
	// 等待校准完成
	while(ADC_GetCalibrationStatus(ADC_x));	
	// 由于没有采用外部触发，所以使用软件触发ADC转换 
	ADC_SoftwareStartConvCmd(ADC_x, ENABLE);
}
/*************************************************************************** 
  * @摘 要 ： 
  * @参 数 ：  xxxx            
  * @返回值：  xxxx
  * @人为解释： 
****************************************************************************/
void adc1Dma1_devInit(void)
{
	ADCx_GPIO_Config();
	ADCx_Mode_Config();
}
/*************************************************************************** 
  * @摘 要 ： 
  * @参 数 ：  xxxx            
  * @返回值：  xxxx
  * @人为解释： 
****************************************************************************/
void  adcGetNum(int *a0Num,int *a1Num,int *b0Num,int *b1Num)
{	
	*a0Num =ADC_ConvertedValue[0];
	*a1Num =ADC_ConvertedValue[1];	
	*b0Num =ADC_ConvertedValue[2];
	*b1Num =ADC_ConvertedValue[3];	
}
/*************************************************************************** 
  * @摘 要 ： 
  * @参 数 ：  xxxx            
  * @返回值：  xxxx
  * @人为解释： 
****************************************************************************/
void  adcCollection(float *a0,float *a1,float *b0,float *b1)
{	
	*a0 =(float) ADC_ConvertedValue[0]/4096.0*3.3;
	*a1 =(float) ADC_ConvertedValue[1]/4096.0*3.3;	
	*b0 =(float) ADC_ConvertedValue[2]/4096.0*3.3;
	*b1 =(float) ADC_ConvertedValue[3]/4096.0*3.3;	
}




u16 get_AdcValue_Chanl(u8 chanl)
{
	switch(chanl)
	{
		case 0 :
			return ADC_ConvertedValue[0];
			//break;
		case 1 :
			return ADC_ConvertedValue[1];
			//break;		
		case 8 :
			return ADC_ConvertedValue[2];
			//break;		
		case 9 :
			return ADC_ConvertedValue[3];
			//break;			
	}
	return 0;
}


