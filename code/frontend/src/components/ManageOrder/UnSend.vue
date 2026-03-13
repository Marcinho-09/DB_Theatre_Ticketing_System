<template>
    <div>
        <div class="header">
            未发货订单
        </div>
        <div class="body">
            <el-table :data="tableData" style="width: 100%" class="table" border>
                <el-table-column prop="operate" label="派发订单" width="127" align="center">
                    <template slot-scope="scope">
                        <el-button size="small" type="success" @click="show_dialog(scope.row)">派发此订单
                        </el-button>
                    </template>
                </el-table-column>

                <el-table-column prop="order_id" label="订单编号" width="80" align="center">
                </el-table-column>
                <el-table-column prop="order_time" label="下单时间" width="200" align="center" :formatter="(row)=>formatTimestamp(row.order_time)">
                </el-table-column>
                <el-table-column prop="ticket_id" label="门票编号" width="80" align="center">
                </el-table-column>
                <el-table-column prop="play_title" label="剧目" width="200" align="center">
                </el-table-column>
                <el-table-column prop="ticket_price" label="门票价格" width="100" align="center">
                </el-table-column>
                <el-table-column prop="ticket_date" label="演出日期" width="200" align="center" :formatter="(row)=>formatDate(row.ticket_date)">
                </el-table-column>
                <el-table-column prop="account_id" label="账号编号" width="80" align="center">
                </el-table-column>
                <el-table-column prop="customer_name" label="订票姓名" width="150" align="center">
                </el-table-column>
                <el-table-column prop="fetch_ticket" label="取票方式" width="150" align="center">
                </el-table-column>
                <el-table-column prop="customer_address" label="派送地址" width="300" align="center">
                </el-table-column>
                <el-table-column prop="order_status" label="订单状态" width="120" align="center" :formatter="(row)=>getStatusText(row.order_status)">
                </el-table-column>
                
            </el-table>

            <el-dialog title="派发订单" :visible.sync="dialog" width="30%">
                <el-form ref="form" :model="form" label-width="120px">

                    <el-form-item label="订票姓名：" prop="customer_name">
                        <!-- <el-select v-model="form.dispatcher_id" placeholder="请选择送餐员编号">

                            <el-option v-for="(item, index)  in disp_range" :key="index" :label="item.disp_id"
                                :value="item.disp_id"></el-option>
                        </el-select> -->
                        <span>{{ form.customer_name }}</span>
                    </el-form-item>
                    <el-form-item label="派送地址：" prop="customer_address">
                        <!-- <el-input v-model="form.deliver_time"></el-input> -->
                        <span>{{ form.customer_address }}</span>
                    </el-form-item>
                </el-form>
                <div style="text-align: center; margin-top: 20px;">
                    <el-button type="primary" @click="add()">
                        确定派发
                    </el-button>
                </div>
            </el-dialog>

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
            dialog: false,
            form: {
                order_id: '',
                customer_name: '',
                customer_address: '',
            },
            // disp_range: [],
        }
    },
    methods: {
        getdata() {
            this.$axios.get("/api/manager/unsend").then((res) => {
                console.log(res.data);
                if (res.data.status == 200) {
                    this.tableData = res.data.tabledata;
                    // this.disp_range = res.data.disp_range;
                }
            })
        },
        show_dialog(row) {
            this.form.order_id = row.order_id;
            this.form.customer_name = row.customer_name;
            this.form.customer_address = row.customer_address;
            this.dialog = true;
        },
        add() {
            this.$axios.post("/api/manager/unsend", this.form).then((res) => {
                if (res.data.status == 200) {
                    this.$message({
                        message: res.data.msg,
                        type: "success"
                    })
                    this.dialog = false;
                    this.getdata();
                }
            })
        },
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
        getStatusText(status) {
            const statusMap = new Map([
                [0, "未付款"],
                [1, "已出票"],
                [2, "已完成"],
            ]);
            return statusMap.get(status);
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

    width: 91%;
    margin: auto;
    margin-top: 30px;
}
</style>