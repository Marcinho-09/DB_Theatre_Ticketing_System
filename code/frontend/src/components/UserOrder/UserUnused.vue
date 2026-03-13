<template>
    <div>
        <div class="header">
            已出票订单
        </div>
        <div class="body">
            <el-table :data="tableData" style="width: 100%" class="table" border>
                <el-table-column prop="play_title" label="剧目" width="100" align="center">
                </el-table-column>
                <el-table-column prop="ticket_price" label="订单价格" width="80" align="center">
                </el-table-column>
                <el-table-column prop="fetch_ticket" label="取票方式" width="100" align="center">
                </el-table-column>
                <el-table-column prop="cons_name" label="订票姓名" width="100" align="center">
                </el-table-column>
                <el-table-column prop="cons_addre" label="收件地址" width="150" align="center">
                </el-table-column>
                <el-table-column prop="venue_size" label="剧场类型" width="120" align="center">
                </el-table-column>
                <el-table-column prop="disp_phone" label="座位号" width="120" align="center">
                </el-table-column>
                <el-table-column prop="ticket_date" label="演出时间" width="116" align="center" :formatter="(row)=>formatDate(row.ticket_date)">
                </el-table-column>
                <el-table-column prop="order_time" label="下单时间" width="116" align="center" :formatter="(row)=>formatTimestamp(row.order_time)">
                </el-table-column>
            </el-table>


        </div>
    </div>
</template>

<script>
export default {
    created() {
        this.getdata()
    },
    data() {
        return {
            tableData: [],
        }
    },
    methods: {
        getdata() {
            this.$axios.get("/api/user/unused").then((res) => {
                console.log(res.data);
                if (res.data.status == 200) {
                    this.tableData = res.data.tabledata;
                }
            })
        },
        //生成显示的日期
        formatDate(timestamp) {
            const date = new Date(timestamp);
            return date.toISOString().split('T')[0];
        },
        formatTimestamp(input) {
            // 容错处理：空值返回N/A
            if (!input) return 'N/A';

            // 统一转换为Date对象
            let date;
            if (typeof input === 'string') {
            // 处理ISO字符串（如"2023-10-05T14:30:00Z"）
            date = new Date(input);
            } else if (typeof input === 'number') {
            // 处理时间戳（支持秒级和毫秒级）
            date = new Date(input < 1e10 ? input * 1000 : input);
            } else if (input instanceof Date) {
            date = new Date(input);
            } else {
            return 'Invalid Date';
            }

            // 校验日期有效性
            if (isNaN(date.getTime())) return 'Invalid Date';

            // 转换为东八区时间（UTC+8）
            const adjustHours = 8;
            const timezoneOffset = date.getTimezoneOffset() * 60 * 1000; // 本地时区偏移
            const east8Time = new Date(date.getTime() + timezoneOffset + adjustHours * 3600 * 1000);

            // 补零函数r
            const pad = n => n.toString().padStart(2, '0');

            // 分解时间组件
            const year = east8Time.getUTCFullYear();
            const month = pad(east8Time.getUTCMonth() + 1);
            const day = pad(east8Time.getUTCDate());
            const hours = pad(east8Time.getUTCHours());
            const minutes = pad(east8Time.getUTCMinutes());
            const seconds = pad(east8Time.getUTCSeconds());

            // 返回带换行符的字符串（\n 或 <br>）
            return `${year}-${month}-${day}  ${hours}:${minutes}:${seconds}`;
        },
    }

}
</script>

<style scoped>
.header {
    width: 100%;
    height: 10%;
    text-align: center;
    line-height: 64px;
    font-size: 20px;
    font-weight: 800;
    border-bottom: 1px solid #e3e3e3;
}

.body {

    width: 68%;
    margin: auto;
    margin-top: 30px;
}
</style>