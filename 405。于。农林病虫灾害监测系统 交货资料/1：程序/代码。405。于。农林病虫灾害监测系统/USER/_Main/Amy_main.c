//······························································//
#include "Amy_app.h"//整和功能头文件引入
#include "gizwits_product.h"
#include "./GizPublic/Amy_gizPublic.h"
//······························································//
/* 相关系统文件包含 */
#include "./Amy_uart1/Amy_uart1.h"//串口功能头文件引入
#include "./Amy_io_out/Amy_io_out.h"//IO设备头文件引入
#include "./Amy_OLED/Amy_OLED.h"//OLED头文件引入
#include "./Amy_dht11/Amy_dht11.h"//DHT11设备头文件引入
#include "./Amy_adc_dma/Amy_adc_dma.h"
#include "./Amy_BH1750/Amy_BH1750.h"
//······························································//
/* 相关功能文件包含 */
u16 temp_dht11 = 0;//温度变量
u16 humi_dht11 = 0;//湿度变量
u16 Adc_Water = 0;//湿度数据
u16 lightData;//光照数据

u8 temp_min = 20;
u8 temp_max = 35;

u8 humi_min = 60;
u8 humi_max = 85;

u8 Water_max = 70;
u16 lightData_min = 100;

u8 sys_state = 0;
//······························································//


//······························································//
int main(void)
{
    //······························································//
    /* 相关局部变量 */
    u8 strTest[30];//格式化数组缓冲区
    //······························································//
    /* 相关临时辅助变量 */

    //······························································//
    /* 系统初始化 */
    SystemInit();//系统初始化
    delay_d.Delay_devInit();//延时功能初始化
    /* 相关硬件的各个部分初始化 */
    uart1_d.Uart1_devInit(115200);//把串口设备进行初始化
    io_d.io_DevInit();//IO输出初始化
    oled096_d.OLED_devInit();//OLED初始化
    oled096_d.OLED_Clear();//清屏
    dht11_d.DHT11_devInit();//把DHT11设备进行初始化
    adcdma_d.adc1Dma1_devInit();
    bh1750_d.BH1750_Config_Init();//BH1750初始化
    /* 相关软件的各个部分初始化 */
    Gizwits_AllInit();//机智云物联网相关初始化

    /* 硬件上电测试校准 */
    delay_d.delay_ms(300);
    printf("ALL is Test OK\r\n");

    if (1)
    {
        /* 显示对应编号的汉字 */
        oled096_d.OLED_ShowChinese(16 * 0, 16 * 0, 8, 16, 1);
        oled096_d.OLED_ShowChinese(16 * 4, 16 * 0, 9, 16, 1);
        oled096_d.OLED_ShowChinese(16 * 0, 16 * 1, 10, 16, 1);
        oled096_d.OLED_ShowChinese(16 * 0, 16 * 2, 11, 16, 1);

        oled096_d.OLED_ShowChinese(16 * 0, 16 * 3, 0, 16, 1);
        oled096_d.OLED_ShowChinese(16 * 1, 16 * 3, 1, 16, 1);
        oled096_d.OLED_ShowChinese(16 * 2, 16 * 3, 2, 16, 1);
        oled096_d.OLED_ShowChinese(16 * 3, 16 * 3, 3, 16, 1);
        oled096_d.OLED_ShowChinese(16 * 4, 16 * 3, 4, 16, 1);
        //        /* 格式化显示内容，把内容刷新到OLED屏幕上 */
        //        sprintf((char *)strTest, "temp: %3d", 123);
        //        oled096_d.OLED_ShowString(16 * 0, 16 * 0, (u8 *)strTest, 16, 1);
        /* 屏幕进行动态刷新 */
        oled096_d.OLED_Refresh();
    }

    //······························································//
    while (1)
    {
        /*# 高优先级任务： #- - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - */
        if (1)
        {

        }

        //······························································//
        /*# 任务： #- - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - */
        if (delay_d.delay_comparison(600) == OK)
        {
            /* 获取温度数据 */
            dht11_d.DHT11_getData( &temp_dht11, &humi_dht11);
            /* OLED显示温湿度数据 */
            sprintf((char *)strTest, "%2dC", temp_dht11);
            oled096_d.OLED_ShowString(16 * 1, 16 * 0, (u8 *)strTest, 16, 1);
            sprintf((char *)strTest, "%2d%%", humi_dht11);
            oled096_d.OLED_ShowString(16 * 5, 16 * 0, (u8 *)strTest, 16, 1);

        }

        /*# 任务： #- - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - */
        if (delay_d.delay_comparison(300) == OK)
        {
            /* 任务功能：获取土壤湿度传感器数据处理并显示 */
            Adc_Water = adcdma_d.get_AdcValue_Chanl(0);

            if (Adc_Water > 4000)
            {
                Adc_Water = 4000;
            }

            if (Adc_Water < 1300)
            {
                Adc_Water = 1300;
            }

            Adc_Water = (4000 - Adc_Water) / 20;

            if (Adc_Water > 100)
            {
                Adc_Water = 100;
            }

            /* OLED显示湿度数据 */
            sprintf((char *)strTest, "%3d%%", Adc_Water);
            oled096_d.OLED_ShowString(16 * 1, 16 * 2, (u8 *)strTest, 16, 1);

            lightData = bh1750_d.bh_data_read();

            if (lightData > 999)
            {
                lightData = 999;
            }

            sprintf((char *)strTest, "%3dLux", lightData);
            oled096_d.OLED_ShowString(16 * 1, 16 * 1, (u8 *)strTest, 16, 1); /* 显示字符串 */
        }

        /*# 任务： #- - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - */
        if (delay_d.delay_comparison(300) == OK)
        {

            if ((temp_dht11 > temp_min && temp_dht11 < temp_max) && (humi_dht11 > humi_min && humi_dht11 < humi_max)
                    && (lightData > lightData_min) && (Adc_Water < Water_max))
            {
                sys_state = 0;
            }
            else if ((temp_dht11 < temp_min || temp_dht11 > temp_max) && (humi_dht11 < humi_min || humi_dht11 > humi_max)
                     && (lightData < lightData_min) && (Adc_Water > Water_max))
            {
                sys_state = 2;
            }
            else
            {
                sys_state = 1;
            }

            if (sys_state == 0)
            {
				DEV_1_OFF;
                oled096_d.OLED_ShowChinese(16 * 5, 16 * 3, 5, 16, 1);
            }
            else if (sys_state == 2)
            {
				DEV_1_TOGGLE;
                oled096_d.OLED_ShowChinese(16 * 5, 16 * 3, 7, 16, 1);
            }
            else
            {
				DEV_1_OFF;
                oled096_d.OLED_ShowChinese(16 * 5, 16 * 3, 6, 16, 1);
            }

            sprintf((char *)strTest, "%2d", temp_min);
            oled096_d.OLED_ShowString(16 * 2.7, 16 * 0, (u8 *)strTest, 8, 1);
            sprintf((char *)strTest, "%2d", humi_min);
            oled096_d.OLED_ShowString(16 * 6.7, 16 * 0, (u8 *)strTest, 8, 1);

            sprintf((char *)strTest, "%2d", temp_max);
            oled096_d.OLED_ShowString(16 * 2.7, 16 * 0.5, (u8 *)strTest, 8, 1);
            sprintf((char *)strTest, "%2d", humi_max);
            oled096_d.OLED_ShowString(16 * 6.7, 16 * 0.5, (u8 *)strTest, 8, 1);


            sprintf((char *)strTest, "%3d", lightData_min);
            oled096_d.OLED_ShowString(16 * 4, 16 * 1, (u8 *)strTest, 8, 1);
            sprintf((char *)strTest, "%3d", Water_max);
            oled096_d.OLED_ShowString(16 * 4, 16 * 2, (u8 *)strTest, 8, 1);
        }

        /*# 任务： #- - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - */
        if (delay_d.delay_comparison(300) == OK)
        {

        }

        /*# 任务： #- - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - */
        if (delay_d.delay_comparison(300) == OK)
        {

        }

        /*# 任务： #- - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - */
        if (delay_d.delay_comparison(500) == OK)
        {
                        userHandle();//用户采集
            //            gizwitsGetNTP();//获取NTP网络时间
        }

        /*# 任务： #- - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - */
        if (delay_d.delay_comparison(100) == OK)
        {
                        gizwitsHandle((dataPoint_t *)&currentDataPoint);//协议处理
        }

        /*# 任务： #- - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - */
        if (delay_d.delay_comparison(300) == OK)
        {
            /* 屏幕进行动态刷新 */
            oled096_d.OLED_Refresh();
        }

        //······························································//
        delay_d.delay_system_1ms();
    }
}

//······························································//










