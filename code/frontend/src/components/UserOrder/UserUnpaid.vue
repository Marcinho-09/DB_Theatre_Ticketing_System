<template>
    <div>
        <div class="header">
            未付款订单
        </div>
        <div class="body">
            <el-table :data="tabledata" style="width: 100%" class="table" border>
                <el-table-column prop="title" label="剧目" width="100" align="center">
                </el-table-column>
                <el-table-column prop="operate" label="操作" width="300" align="center">
                    <template slot-scope="scope">
                        <el-button size="small" type="primary" @click="showdia_py(scope.row)">付款
                        </el-button>

                        <el-button size="small" type="success" @click="showdia_ch(scope.row)">修改订单
                        </el-button>

                        <el-button size="small" type="danger" @click="showdia_dl(scope.row)">取消订单
                        </el-button>
                    </template>
                </el-table-column>
                <el-table-column prop="price" label="订单价格" width="100" align="center">
                </el-table-column>
                <el-table-column prop="fetch_ticket" label="取票方式" width="100" align="center">
                </el-table-column>
                <el-table-column prop="order_time" label="下单时间" width="200" align="center" :formatter="(row)=>formatTimestamp(row.order_time)">
                </el-table-column>
                <el-table-column prop="cons_name" label="订票姓名" width="100" align="center">
                </el-table-column>
                <el-table-column prop="cons_addre" label="收件地址" width="200" align="center">
                </el-table-column>
                <el-table-column prop="venue_size" label="剧场类型" width="100" align="center">
                </el-table-column>
                <el-table-column prop="price" label="座位号" width="100" align="center">
                </el-table-column>
                <el-table-column prop="ticket_date" label="演出时间" width="100" align="center" :formatter="(row)=>formatDate(row.ticket_date)">
                </el-table-column>
            </el-table>

            <el-dialog title="付款" :visible.sync="dialog_pay" width="30%">
                <img :src="require('../../assets/收款码.jpg')" class="poster-image" alt="收款码" style="width: 180px">
                <div style="text-align: center;">
                    <el-button type="primary" @click="pay">
                        完成付款
                    </el-button>
                </div>
            </el-dialog>

            <el-dialog title="修改订单" :visible.sync="dialog_chnage" width="30%">
                <el-form ref="form" :model="form_change" label-width="100px">
                    <el-form-item label="取票方式：">
                        <el-select v-model="form_change.fetch_ticket" placeholder="请选择取票方式">
                                <el-option label="自助取票" value="自助取票"></el-option>
                                <el-option label="快递派送" value="快递派送"></el-option>
                        </el-select>
                    </el-form-item>
                    <el-form-item label="订票姓名：">
                        <el-input v-model="form_change.cons_name"></el-input>
                    </el-form-item>
                    <el-form-item label="收件地址：">
                        <el-input v-model="form_change.cons_addre"></el-input>
                    </el-form-item>
                </el-form>
                <div style="text-align: center;">
                    <el-button type="primary" @click="change">
                        确认修改
                    </el-button>
                </div>
            </el-dialog>

            <el-dialog title="取消订单" :visible.sync="dialog_delete" width="30%">
                <div>
                    确定取消此订单吗？
                </div>
                <div style="text-align: center;">
                    <el-button type="primary" @click="order_delete">
                        确定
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
            tabledata: [],
            dialog_chnage: false,
            dialog_delete: false,
            dialog_pay: false,
            fetch_ticket: '',
            ticket_date: '',
            form_pay: {
                order_id: '',
                order_status: '',
            },
            form_change: {
                order_id: '',
                cons_addre: '',
                cons_name: '',
                fetch_ticket: '',
            },
            delete_id: '',
        }
    },
    methods: {
        getdata() {
            this.$axios.get("/api/user/unpaid").then((res) => {
                console.log(res.data);
                if (res.data.status == 200) {
                    this.tabledata = res.data.tabledata;
                }
            })
        },
        formatDate(timestamp) {
            const date = new Date(timestamp);
            return date.toISOString().split('T')[0];
        },
        formatTimestamp(input) {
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

            // 补零函数
            const pad = n => n.toString().padStart(2, '0');

            // 分解时间组件
            const year = east8Time.getUTCFullYear();
            const month = pad(east8Time.getUTCMonth() + 1);
            const day = pad(east8Time.getUTCDate());
            const hours = pad(east8Time.getUTCHours());
            const minutes = pad(east8Time.getUTCMinutes());
            const seconds = pad(east8Time.getUTCSeconds());

            // 返回带换行符的字符串（\n 或 <br>）
            return `${year}-${month}-${day}\n${hours}:${minutes}:${seconds}`;
        },
        // showdia_pay(row) {
        //     this.form_pay.order_id = row.order_id;
        //     this.dialog_pay = true;
        // },
        // pay() {
        //     this.$axios.post("/api/user/unsend", this.form_change).then((res) =>{
        //         console.log(res.data);
        //         if (res.data.status == 200) {
        //             this.$message({
        //                 message: res.data.msg,
        //                 type: "success"
        //             })
        //             this.getdata()
        //             this.dialog_pay = false;
        //         }
        //     })
        // },
        showdia_ch(row) {
            this.form_change.order_id = row.order_id;
            this.form_change.cons_name = row.cons_name;
            this.form_change.cons_addre = row.cons_addre;
            this.form_change.fetch_ticket = row.fetch_ticket;
            this.dialog_chnage = true;
        },
        change() {
            this.$axios.post("/api/user/unpaid", this.form_change).then((res) => {
                console.log(res.data);
                if (res.data.status == 200) {
                    this.$message({
                        message: res.data.msg,
                        type: "success"
                    })
                    this.getdata()
                    this.dialog_chnage = false;
                }
            })
        },
        showdia_dl(row) {
            this.delete_id = row.order_id;
            this.dialog_delete = true;
        },
        order_delete() {
            this.$axios.delete("/api/user/unpaid", { data: { delete_id: this.delete_id } }).then((res) => {
                console.log(res.data);
                if (res.data.status == 200) {
                    this.$message({
                        message: res.data.msg,
                        type: "success"
                    })
                    this.getdata()
                    this.dialog_delete = false;
                }
            })
        },
        showdia_py(row) {
            this.form_pay.order_id = row.order_id;
            this.dialog_pay = true;
        },
        pay() {
            this.$axios.put("/api/user/unpaid", this.form_pay).then((res) => {
                console.log(res.data);
                if (res.data.status == 200) {
                    this.$message({
                        message: res.data.msg,
                        type: "success"
                    })
                    this.getdata()
                    this.dialog_pay = false;
                }
            })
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
    width: 85%;
    margin: auto;
    margin-top: 30px;
}

.poster-image {
  max-width: 100%;
  max-height: 400px;
  border-radius: 4px;
  box-shadow: 0 2px 12px 0 rgba(0,0,0,.1);
  object-position: center;
  margin-left: 25%;
  margin-bottom: 20px;
}

/*
.table {
    margin-left: 50px;
} */


</style>