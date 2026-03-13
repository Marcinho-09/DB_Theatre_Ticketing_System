<template>
    <div>
        <div class="header">
            剧目管理
        </div>
        <div class="body">
            <el-table :data="tableData" style="width: 89%" class="table">
                <el-table-column prop="play_title" label="剧目名称" width="200" align="center">
                </el-table-column>
                <el-table-column prop="play_language" label="演出语言" width="100" align="center">
                </el-table-column>
                <el-table-column prop="play_type" label="演出类型" width="200" align="center">
                </el-table-column>
                <el-table-column prop="start_date" label="首演日期" width="200" align="center" :formatter="(row)=>formatDate(row.start_date)">
                </el-table-column>
                <el-table-column prop="end_date" label="末场日期" width="200" align="center" :formatter="(row)=>formatDate(row.end_date)">
                </el-table-column>
                <el-table-column prop="start_time" label="演出开始时间" width="150" align="center">
                </el-table-column>
                <el-table-column prop="end_time" label="预计结束时间" width="150" align="center">
                </el-table-column>
                <el-table-column prop="venue_type" label="剧场类型" width="100" align="center">
                </el-table-column>
                <el-table-column prop="venue_id" label="剧场编号" width="80" align="center">
                </el-table-column>
                <el-table-column prop="operate" label="操作" width="200" align="center">
                    <template slot-scope="scope">
                        <el-button size="small" type="warning" @click="showdia_chg(scope.row)">修改
                        </el-button>

                        <el-button size="small" type="danger" @click="showdia_dlt(scope.row)">删除
                        </el-button>
                    </template>
                </el-table-column>
            </el-table>

            <div class="button-container">
                <el-button icon="el-icon-plus" size="small" type="success" @click="showdia_add()">添加剧目
                </el-button>
            </div>

            <el-dialog title="添加剧目" :visible.sync="dia_add" width="50%">
                <el-form ref="add_form" :model="add_form" label-width="150px" :rules="add_form_rules">
                    <el-form-item label="剧目名称：" prop="play_title">
                        <el-input v-model="add_form.play_title"></el-input>
                    </el-form-item>
                    <el-form-item label="演出语言：" prop="play_language">
                        <el-input v-model="add_form.play_language"></el-input>
                    </el-form-item>
                    <el-form-item label="演出类型：" prop="play_type">
                        <el-input v-model="add_form.play_type"></el-input>
                    </el-form-item>
                    <el-form-item label="剧场类型：" prop="venue_type">
                        <el-input v-model="add_form.venue_type"></el-input>
                    </el-form-item>
                    <el-form-item label="剧场编号：" prop="venue_id">
                        <el-input v-model="add_form.venue_id"></el-input>
                    </el-form-item>
                    <el-form-item label="首演日期：" prop="start_date">
                        <el-input v-model="add_form.start_d"></el-input>
                    </el-form-item>
                    <el-form-item label="末场日期：" prop="end_date">
                        <el-input v-model="add_form.end_d"></el-input>
                    </el-form-item>
                    <el-form-item label="演出开始时间：" prop="start_time">
                        <el-input v-model="add_form.start_t"></el-input>
                    </el-form-item>
                    <el-form-item label="预计结束时间：" prop="end_time">
                        <el-input v-model="add_form.end_t"></el-input>
                    </el-form-item>
                </el-form>
                <div style="text-align: center;">
                    <el-button type="primary" @click="addshop()">
                        添加
                    </el-button>
                </div>
            </el-dialog>

            <el-dialog title="修改剧目" :visible.sync="dia_chg" width="50%">
                <el-form ref="form" :model="chg_form" label-width="100px">
                    <el-form-item label="剧目名称：">
                        <span>{{ chg_form.play_title }}</span>
                    </el-form-item>
                    <el-form-item label="演出语言：">
                        <el-input v-model="chg_form.play_language" placeholder="请输入语言类型"></el-input>
                    </el-form-item>
                    <el-form-item label="演出类型：">
                        <el-input v-model="chg_form.play_type" placeholder="请输入演出类型"></el-input>
                    </el-form-item>
                    <el-form-item label="剧场类型：">
                        <el-input v-model="chg_form.venue_type" placeholder="请输入“大剧场”或“中剧场”或“小剧场“"></el-input>
                    </el-form-item>
                    <el-form-item label="剧场编号：">
                        <el-input v-model="chg_form.venue_id" placeholder="请输入编号数字"></el-input>
                    </el-form-item>
                    <el-form-item label="首演日期：" prop="start_d" placeholder="输入格式2024-09-14">
                        <el-input v-model="add_form.start_d"></el-input>
                    </el-form-item>
                    <el-form-item label="末场日期：" prop="end_d" placeholder="输入格式2024-09-15">
                        <el-input v-model="add_form.end_d"></el-input>
                    </el-form-item>
                    <el-form-item label="演出开始时间：" prop="start_t" placeholder="输入格式00:00">
                        <el-input v-model="add_form.start_t"></el-input>
                    </el-form-item>
                    <el-form-item label="预计结束时间：" prop="end_t" placeholder="输入格式11:00">
                        <el-input v-model="add_form.end_t"></el-input>
                    </el-form-item>
                </el-form>
                <div style="text-align: center;">
                    <el-button type="primary" @click="changeshop()">
                        修改
                    </el-button>
                </div>
            </el-dialog>
            <el-dialog title="删除剧目" :visible.sync="dia_dlt" width="40%">
                <div>
                    确定删除此剧目吗？
                </div>
                <div style="text-align: center;">
                    <el-button type="primary" @click="deleteshop()">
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
            tableData: [],
            dia_add: false,
            dia_chg: false,
            dia_dlt: false,
            add_form: {
                play_title: '',
                play_language: '',
                play_type: '',
                venue_type: '',
                venue_id: '',
                start_d: '',
                end_d: '',
                start_t: '',
                end_t: '',
                action: "add",
            },
            chg_form: {
                play_title: '',
                play_language: '',
                play_type: '',
                venue_type: '',
                venue_id: '',
                start_d: '',
                end_d: '',
                start_t: '',
                end_t: '',
                action: "change",
            },
            want_delete: '',
            add_form_rules: {
                play_title: [{ required: true, message: '必填项', trigger: 'blur' }],
                play_language: [{ required: true, message: '必填项', trigger: 'blur' }],
                play_type: [{ required: true, message: '必填项', trigger: 'blur' }],
                venue_type: [{ required: true, message: '必填项', trigger: 'blur' }],
                venue_id: [{ required: true, message: '必填项', trigger: 'blur' }],
                start_d: [{ required: true, message: '必填项', trigger: 'blur' }],
                end_d: [{ required: true, message: '必填项', trigger: 'blur' }],
                start_t: [{ required: true, message: '必填项', trigger: 'blur' }],
                end_t: [{ required: true, message: '必填项', trigger: 'blur' }]
            }
        }
    },
    methods: {
        getdata() {
            this.$axios.get("/api/manager/shop").then((res) => {
                console.log(res.data);
                if (res.data.status == 200) {
                    this.tableData = res.data.tabledata;
                }
            })
        },
        showdia_add() {
            this.dia_add = true;
        },
        addshop() {
            this.$refs.add_form.validate(valid => {
                if (!valid)
                    return;
                else //验证通过再发送请求
                    this.$axios.post("/api/manager/shop", this.add_form).then((res) => {
                        console.log(res.data);
                        if (res.data.status == 200) {
                            this.$message({
                                message: "添加成功",
                                type: "success"
                            })
                            this.dia_add = false;
                            this.getdata();
                        } else {
                            this.$message({
                                message: res.data.msg,
                                type: "error"
                            })
                        }
                    })
            })


        },
        showdia_chg(row) {
            this.chg_form.play_title = row.play_title;
            this.chg_form.play_language = row.play_language;
            this.chg_form.play_type = row.play_type;
            this.chg_form.venue_type = row.venue_type;
            this.chg_form.start_d = row.start_d;
            this.chg_form.end_d = row.end_d;
            this.chg_form.start_t = row.start_t;
            this.chg_form.end_t = row.end_t;
            this.dia_chg = true;
        },
        changeshop() {
            this.$axios.post("/api/manager/shop", this.chg_form).then((res) => {
                console.log(res.data);
                if (res.data.status == 200) {
                    this.$message({
                        message: "修改成功",
                        type: "success"
                    })
                    this.dia_chg = false;
                    this.getdata();
                }
            })
        },
        showdia_dlt(row) {
            this.want_delete = row.play_title;
            this.dia_dlt = true;
        },
        deleteshop() {
            this.$axios.delete("/api/manager/shop", { data: { want_delete: this.want_delete } }).then((res) => {
                if (res.data.status == 200) {
                    this.$message({
                        message: res.data.msg,
                        type: "success"
                    })
                    this.getdata()
                    this.dia_dlt = false;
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

    width: 80%;
    margin: auto;
    margin-top: 30px;
}

.el-input {
    width: 350px;
}

.button-container {
    text-align: center;
    margin-top: 20px;
}
</style>