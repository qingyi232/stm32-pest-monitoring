/**
************************************************************
* @file         gizwits_product.c
* @brief        Gizwits control protocol processing, and platform-related hardware initialization 
* @author       Gizwits
* @date         2017-07-19
* @version      V03030000
* @copyright    Gizwits
*
* @note         Gizwits is only for smart hardware
*               Gizwits Smart Cloud for Smart Products
*               Links | Value Added | Open | Neutral | Safety | Own | Free | Ecology
*               www.gizwits.com
*
***********************************************************/
#include <stdio.h>
#include <string.h>
#include "gizwits_product.h"
#include "Amy_sys.h"
/********************************************************************************/
extern u16 temp_dht11 ;//温度变量
extern u16 humi_dht11 ;//湿度变量
extern u16 Adc_Water ;//湿度数据
extern u16 lightData;//光照数据

extern u8 temp_min ;
extern u8 temp_max ;

extern u8 humi_min ;
extern u8 humi_max ;

extern u8 Water_max ;
extern u16 lightData_min ;

extern u8 sys_state ;


/********************************************************************************/
static uint32_t timerMsCount;

/** Current datapoint */
dataPoint_t currentDataPoint;

/**@} */
/**@name Gizwits User Interface
* @{
*/

/**
* @brief Event handling interface

* Description:

* 1. Users can customize the changes in WiFi module status

* 2. Users can add data points in the function of event processing logic, such as calling the relevant hardware peripherals operating interface

* @param [in] info: event queue
* @param [in] data: protocol data
* @param [in] len: protocol data length
* @return NULL
* @ref gizwits_protocol.h
*/
int8_t gizwitsEventProcess(eventInfo_t *info, uint8_t *gizdata, uint32_t len)
{
    uint8_t i = 0;
    dataPoint_t *dataPointPtr = (dataPoint_t *)gizdata;
    moduleStatusInfo_t *wifiData = (moduleStatusInfo_t *)gizdata;
    protocolTime_t *ptime = (protocolTime_t *)gizdata;
    
#if MODULE_TYPE
    gprsInfo_t *gprsInfoData = (gprsInfo_t *)gizdata;
#else
    moduleInfo_t *ptModuleInfo = (moduleInfo_t *)gizdata;
#endif

    if((NULL == info) || (NULL == gizdata))
    {
        return -1;
    }

    for(i=0; i<info->num; i++)
    {
        switch(info->event[i])
        {

        case EVENT_sys_state:
            currentDataPoint.valuesys_state = dataPointPtr->valuesys_state;
            GIZWITS_LOG("Evt: EVENT_sys_state %d\n", currentDataPoint.valuesys_state);
            switch(currentDataPoint.valuesys_state)
            {
            case sys_state_VALUE0:
                //user handle
                break;
            case sys_state_VALUE1:
                //user handle
                break;
            case sys_state_VALUE2:
                //user handle
                break;
            default:
                break;
            }
            break;

        case EVENT_temp_dht11:
            currentDataPoint.valuetemp_dht11 = dataPointPtr->valuetemp_dht11;
            GIZWITS_LOG("Evt:EVENT_temp_dht11 %d\n",currentDataPoint.valuetemp_dht11);
            //user handle
            break;
        case EVENT_humi_dht11:
            currentDataPoint.valuehumi_dht11 = dataPointPtr->valuehumi_dht11;
            GIZWITS_LOG("Evt:EVENT_humi_dht11 %d\n",currentDataPoint.valuehumi_dht11);
            //user handle
            break;
        case EVENT_Adc_Water:
            currentDataPoint.valueAdc_Water = dataPointPtr->valueAdc_Water;
            GIZWITS_LOG("Evt:EVENT_Adc_Water %d\n",currentDataPoint.valueAdc_Water);
            //user handle

            break;
        case EVENT_temp_min:
            currentDataPoint.valuetemp_min = dataPointPtr->valuetemp_min;
            GIZWITS_LOG("Evt:EVENT_temp_min %d\n",currentDataPoint.valuetemp_min);
            //user handle
		temp_min = currentDataPoint.valuetemp_min;
            break;
        case EVENT_temp_max:
            currentDataPoint.valuetemp_max = dataPointPtr->valuetemp_max;
            GIZWITS_LOG("Evt:EVENT_temp_max %d\n",currentDataPoint.valuetemp_max);
            //user handle
		temp_max = currentDataPoint.valuetemp_max;
            break;
        case EVENT_humi_min:
            currentDataPoint.valuehumi_min = dataPointPtr->valuehumi_min;
            GIZWITS_LOG("Evt:EVENT_humi_min %d\n",currentDataPoint.valuehumi_min);
            //user handle
		humi_min = currentDataPoint.valuehumi_min;
            break;
        case EVENT_humi_max:
            currentDataPoint.valuehumi_max = dataPointPtr->valuehumi_max;
            GIZWITS_LOG("Evt:EVENT_humi_max %d\n",currentDataPoint.valuehumi_max);
            //user handle
		humi_max = currentDataPoint.valuehumi_max;
            break;
        case EVENT_Water_max:
            currentDataPoint.valueWater_max = dataPointPtr->valueWater_max;
            GIZWITS_LOG("Evt:EVENT_Water_max %d\n",currentDataPoint.valueWater_max);
            //user handle
		Water_max = currentDataPoint.valueWater_max;
            break;
        case EVENT_lightData:
            currentDataPoint.valuelightData = dataPointPtr->valuelightData;
            GIZWITS_LOG("Evt:EVENT_lightData %d\n",currentDataPoint.valuelightData);
            //user handle
            break;
        case EVENT_lightData_min:
            currentDataPoint.valuelightData_min = dataPointPtr->valuelightData_min;
            GIZWITS_LOG("Evt:EVENT_lightData_min %d\n",currentDataPoint.valuelightData_min);
            //user handle
		lightData_min = currentDataPoint.valuelightData_min;
            break;


        case WIFI_SOFTAP:
            break;
        case WIFI_AIRLINK:
            break;
        case WIFI_STATION:
            break;
        case WIFI_CON_ROUTER:
 
            break;
        case WIFI_DISCON_ROUTER:
 
            break;
        case WIFI_CON_M2M:
 
            break;
        case WIFI_DISCON_M2M:
            break;
        case WIFI_RSSI:
            GIZWITS_LOG("RSSI %d\n", wifiData->rssi);
            break;
        case TRANSPARENT_DATA:
            GIZWITS_LOG("TRANSPARENT_DATA \n");
            //user handle , Fetch data from [data] , size is [len]
            break;
        case WIFI_NTP:
            GIZWITS_LOG("WIFI_NTP : [%d-%d-%d %02d:%02d:%02d][%d] \n",ptime->year,ptime->month,ptime->day,ptime->hour,ptime->minute,ptime->second,ptime->ntp);
            break;
        case MODULE_INFO:
            GIZWITS_LOG("MODULE INFO ...\n");
#if MODULE_TYPE
            GIZWITS_LOG("GPRS MODULE ...\n");
            //Format By gprsInfo_t
            GIZWITS_LOG("moduleType : [%d] \n",gprsInfoData->Type);
#else
            GIZWITS_LOG("WIF MODULE ...\n");
            //Format By moduleInfo_t
            GIZWITS_LOG("moduleType : [%d] \n",ptModuleInfo->moduleType);
#endif
        break;
        default:
            break;
        }
    }

    return 0;
}

/**
* User data acquisition

* Here users need to achieve in addition to data points other than the collection of data collection, can be self-defined acquisition frequency and design data filtering algorithm

* @param none
* @return none
*/
void userHandle(void)
{
 /*

    */
    currentDataPoint.valuesys_state = sys_state;
    currentDataPoint.valuetemp_dht11 = temp_dht11;
    currentDataPoint.valuehumi_dht11 = humi_dht11;
    currentDataPoint.valueAdc_Water = Adc_Water;
    currentDataPoint.valuetemp_min = temp_min;
    currentDataPoint.valuetemp_max = temp_max;
    currentDataPoint.valuehumi_min = humi_min;
    currentDataPoint.valuehumi_max = humi_max;
    currentDataPoint.valueWater_max = Water_max;
    currentDataPoint.valuelightData = lightData;
    currentDataPoint.valuelightData_min = lightData_min;    
}

/**
* Data point initialization function

* In the function to complete the initial user-related data
* @param none
* @return none
* @note The developer can add a data point state initialization value within this function
*/
void userInit(void)
{
    memset((uint8_t*)&currentDataPoint, 0, sizeof(dataPoint_t));
    
    /** Warning !!! DataPoint Variables Init , Must Within The Data Range **/ 
    /*
    currentDataPoint.valuesys_state = ;
    currentDataPoint.valuetemp_dht11 = ;
    currentDataPoint.valuehumi_dht11 = ;
    currentDataPoint.valueAdc_Water = ;
    currentDataPoint.valuetemp_min = ;
    currentDataPoint.valuetemp_max = ;
    currentDataPoint.valuehumi_min = ;
    currentDataPoint.valuehumi_max = ;
    currentDataPoint.valueWater_max = ;
    currentDataPoint.valuelightData = ;
    currentDataPoint.valuelightData_min = ;
    */

}


/**
* @brief  gizTimerMs

* millisecond timer maintenance function ,Millisecond increment , Overflow to zero

* @param none
* @return none
*/
void gizTimerMs(void)
{
    timerMsCount++;
}

/**
* @brief gizGetTimerCount

* Read system time, millisecond timer

* @param none
* @return System time millisecond
*/
uint32_t gizGetTimerCount(void)
{
    return timerMsCount;
}

/**
* @brief mcuRestart

* MCU Reset function

* @param none
* @return none
*/
void mcuRestart(void)
{

}
/**@} */

/**
* @brief TIMER_IRQ_FUN

* Timer Interrupt handler function

* @param none
* @return none
*/
void TIMER_IRQ_FUN(void)
{
  gizTimerMs();
}

/**
* @brief UART_IRQ_FUN

* UART Serial interrupt function ，For Module communication

* Used to receive serial port protocol data between WiFi module

* @param none
* @return none
*/
void UART_IRQ_FUN(void)
{
  uint8_t value = 0;
  //value = USART_ReceiveData(USART2);//STM32 test demo
  gizPutData(&value, 1);
}


/**
* @brief uartWrite

* Serial write operation, send data to the WiFi module

* @param buf      : Data address
* @param len       : Data length
*
* @return : Not 0,Serial send success;
*           -1，Input Param Illegal
*/
int32_t uartWrite(uint8_t *buf, uint32_t len)
{
    uint32_t i = 0;
    
    if(NULL == buf)
    {
        return -1;
    }
    
    #ifdef PROTOCOL_DEBUG
    GIZWITS_LOG("MCU2WiFi[%4d:%4d]: ", gizGetTimerCount(), len);
    for(i=0; i<len; i++)
    {
        GIZWITS_LOG("%02x ", buf[i]);
    }
    GIZWITS_LOG("\n");
    #endif

for(i=0; i<len; i++)
{
    USART_SendData(USART2,buf[i]);
    while(USART_GetFlagStatus(USART2,USART_FLAG_TC)==RESET); 
    if(i >=2 && buf[i] == 0xFF)
    {
        USART_SendData(USART2,0x55);
        while(USART_GetFlagStatus(USART2,USART_FLAG_TC)==RESET);
    }
}

    
    return len;
}


