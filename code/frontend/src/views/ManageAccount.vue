<template>
    <div>
        <div class="header">
            账号管理
        </div>
        <div class="body">
            <el-table :data="tableData" style="width: 89%" class="table">
                <el-table-column prop="account_id" label="账号编号" width="100" align="center">
                </el-table-column>
                <el-table-column prop="account_name" label="用户名" width="150" align="center">
                </el-table-column>
                <el-table-column prop="phone_number" label="手机号码" width="150" align="center">
                </el-table-column>
                <el-table-column prop="account_level" label="账号等级" width="80" align="center">
                </el-table-column>
                <el-table-column prop="account_type" label="账号类型" width="120" align="center" :formatter="(row)=>getTypeText(row.account_type)">
                </el-table-column>
                <el-table-column prop="operate" label="操作" width="300" align="center">
                    <template slot-scope="scope">
                        <el-button size="small" type="primary" @click="showdia_chg(scope.row)">更改类型
                        </el-button>
                        <el-button size="small" type="success" @click="showdia_rwd(scope.row)">升级
                        </el-button>
                        <el-button size="small" type="danger" @click="showdia_dlt(scope.row)">封停
                        </el-button>
                    </template>
                </el-table-column>
                <!-- <el-table-column prop="operate" label="处理" width="200" align="center">
                    
                </el-table-column> -->
            </el-table>
            <template slot-scope="scope">
                        <el-button icon="el-icon-plus" size="small" type="success" @click="showdia_add()">添加账号
                        </el-button>
            </template>

            <el-dialog title="添加账号" :visible.sync="dia_add" width="30%">
                <el-form ref="add_form" :model="add_form" label-width="120px" :rules="add_form_rules">
                    <el-form-item label="账号编号：" prop="account_id">
                        <el-input v-model="add_form.dispatcher_id"></el-input>
                    </el-form-item>
                    <el-form-item label="用户名：" prop="account_name">
                        <el-input v-model="add_form.dispatcher_name"></el-input>
                    </el-form-item>
                    <el-form-item label="手机号码：" prop="phone_number">
                        <el-input v-model="add_form.dispatcher_phone"></el-input>
                    </el-form-item>
                </el-form>
                <div style="text-align: center;">
                    <el-button type="primary" @click="adddispatcher()">
                        添加
                    </el-button>
                </div>
            </el-dialog>


            <el-dialog title="封停" :visible.sync="dia_dlt" width="30%">
                <div>
                    确定封停此账号吗？
                </div>
                <div style="text-align: center;">
                    <el-button type="primary" @click="deletedispatcher()" style="margin-top: 25px;">
                        确定
                    </el-button>
                </div>
            </el-dialog>

            <el-dialog title="升级" :visible.sync="dia_rwd" width="30%">
                <div>
                    确定升级此账号的等级吗？
                </div>
                <div style="text-align: center;">
                    <el-button type="primary" @click="upgradeaccount()" style="margin-top: 25px;">
                        确定
                    </el-button>
                </div>
            </el-dialog>

            <el-dialog title="更改类型" :visible.sync="dia_chg" width="30%">
                <div>
                    确定修改此账号的类型吗？
                </div>
                <div style="text-align: center;">
                    <el-button type="primary" @click="changetype()" style="margin-top: 25px;">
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
            dia_dlt: false,
            dia_chg: false,
            dia_rwd: false,
            add_form: {
                account_id: '',
                account_name: '',
                phone_number: '',
            },
            change_form: {
                account_id: '',
            },
            upgrade_form: {
                account_id: '',
            },
            want_delete: '',
            add_form_rules: {
                account_id: [{ required: true, message: '必填项', trigger: 'blur' }],
                account_name: [{ required: true, message: '必填项', trigger: 'blur' }],
                phone_number: [{ required: true, message: '必填项', trigger: 'blur' }]

            },

        }
    },
    methods: {
        getdata() {
            this.$axios.get("/api/manager/accounts").then((res) => {
                console.log(res.data);
                if (res.data.status == 200) {
                    this.tableData = res.data.tabledata;
                }
            })
        },
        showdia_add() {
            this.dia_add = true;
        },
        adddispatcher() {
            this.$refs.add_form.validate(valid => {
                if (!valid)
                    return;
                else //验证通过再发送请求
                    this.$axios.post("/api/manager/accounts", this.add_form).then((res) => {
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
        showdia_dlt(row) {
            this.want_delete = row.account_id;
            this.dia_dlt = true;
        },
        deletedispatcher() {
            this.$axios.delete("/api/manager/accounts", { data: { want_delete: this.want_delete } }).then((res) => {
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
        showdia_chg(row) {
            this.change_form.account_id = row.account_id;
            this.dia_chg = true;
        },
        changetype() {
            this.$axios.put("/api/manager/accounts", this.change_form).then((res) => {
                if(res.data.status == 200) {
                    this.$message({
                        message: res.data.msg,
                        type: "success"
                    })
                    this.getdata()
                    this.dia_chg = false;
                }
            })
        },
        showdia_rwd(row) {
            this.upgrade_form.account_id = row.account_id;
            this.dia_rwd = true;
        },
        upgradeaccount() {
            this.$axios.patch("/api/manager/accounts", this.upgrade_form).then((res) => {
                if(res.data.status == 200) {
                    this.$message({
                        message: res.data.msg,
                        type: "success"
                    })
                    this.getdata()
                    this.dia_rwd = false;
                }
            })
        },
        getTypeText(type) {
            const typeMap = new Map([
                [0, "管理员"],
                [1, "用户"],
            ]);
            return typeMap.get(type);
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
</style>